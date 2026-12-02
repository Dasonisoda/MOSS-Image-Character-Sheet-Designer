"""Condition the selected regions of a dense sheet on a single sampling canvas."""
import json

from .catalog import CONTRACT
from .state import compact


ANGLES = {
    'face_front': 'front', 'face_left': 'a profile facing right',
    'face_right': 'a profile facing left', 'face_3q_left': 'a three-quarter face looking right',
    'face_3q_right': 'a three-quarter face looking left', 'face_back': 'the back of the head',
}


def local_layout(items, summary):
    return compact(dict(summary={'caption': summary, 'canvas': 'multi_panel'}, items=items,
                        bbox_coord_space='abs_centralized', bbox_format='yxyx'))


def portrait_order(panels, overrides):
    if any(p['id'] in overrides for p in panels):
        return ''
    rows = {}
    for panel in sorted(panels, key=lambda p: (p['bbox_px'][1], p['bbox_px'][0])):
        rows.setdefault(panel['bbox_px'][1], []).append(ANGLES[panel['id']])
    if len(rows) == 3 and all(len(row) == 2 for row in rows.values()):
        first, second, last = (' and '.join(row) for row in rows.values())
        return (f'In the two-column portrait block, the first row shows the {first}, '
                f'the second row shows {second}, the bottom row shows {last}.')
    return 'Portraits in reading order: ' + '; '.join(' and '.join(row) for row in rows.values()) + '.'


def frame_portraits(items, panels, overrides, mixed):
    for item, panel in zip(items, panels):
        top, left, bottom, right = item['bbox']
        side = min(bottom-top, right-left)
        inset = (left+right-side)//2
        item['bbox'] = [top, inset, bottom, inset+side]
        if panel['id'] in overrides:
            continue
        caption = item['caption'].replace('close-up headshot', 'complete bust')
        item['caption'] = (caption.replace('cropped at the shoulders', 'including crown and shoulders' if mixed else 'including the hair, headwear and shoulders')
                           .replace('A close-up of the back of the head and shoulders', 'A rear bust with the complete back of the head and shoulders'))


class MOSSImageSheetPanelConditioning:
    CATEGORY = 'MOSS-Image/Character Sheet'
    FUNCTION = 'encode'
    RETURN_TYPES = ('CONDITIONING',)

    @classmethod
    def INPUT_TYPES(cls):
        return {'required': {'positive': ('CONDITIONING',), 'clip': ('CLIP',), 'sheet_plan': ('MOSS_SHEET_PLAN',)}}

    def encode(self, positive, clip, sheet_plan):
        from node_helpers import conditioning_set_values

        result, features = sheet_plan
        state = result['canonical_state']
        panels = result['layout_plan']['panels']
        kinds = {p['kind'] for p in panels}
        dense_heads = sum(p['kind']=='portrait' for p in panels) >= 3
        detail_pair = {p['id'] for p in panels} == {'hands', 'feet'}
        if result['resolved_format'] != 'layout_json' or not (dense_heads or detail_pair or {'body','clothing'} <= kinds):
            return (positive,)

        def encode_text(text):
            return clip.encode_from_tokens_scheduled(clip.tokenize(text))

        draft = result['layout_draft']
        overrides = state.get('view_prompts', {})
        layout = json.loads(result['prompt'])
        items = layout['items']
        if kinds == {'portrait'}:
            frame_portraits(items, panels, overrides, mixed=False)
            summary = draft['summary']['caption'].replace('close-up head portraits', 'separate bust drawings')
            order = portrait_order(panels, overrides)
            text = ' '.join(filter(None, [summary, order, 'Each bust includes the complete hair silhouette, headwear and shoulders.']))
            layout['summary']['caption'] = text
            return (encode_text(compact(layout)),)

        background = state['background'].replace('_', ' ')
        groups = {}
        pair_garments = not any(p['kind'] == 'clothing' and p['id'] in overrides for p in panels)
        for panel, item in zip(panels, items):
            grouped = panel['kind'] in ('portrait','body') or (pair_garments and panel['kind'] == 'clothing')
            key = panel['kind'] if grouped else panel['id']
            groups.setdefault(key, []).append((panel,item))
        conditioning = list(positive)
        width, height = result['width'], result['height']
        style = CONTRACT['styles'][state['style']] or features.get('shared','')
        for key, members in groups.items():
            cells, entries = zip(*members)
            top = min(i['bbox'][0] for i in entries)
            left = min(i['bbox'][1] for i in entries)
            bottom = max(i['bbox'][2] for i in entries)
            right = max(i['bbox'][3] for i in entries)
            cy, cx = (top+bottom)//2, (left+right)//2
            for item in entries:
                a,b,c,d = item['bbox']
                item['bbox'] = [a-cy,b-cx,c-cy,d-cx]
            if key == 'portrait':
                frame_portraits(entries, cells, overrides, mixed=True)
                order = portrait_order(cells, overrides)
                if order and [p['id'] for p in cells] == list(ANGLES) and len({p['bbox_px'][0] for p in cells}) == 2:
                    order = ('Six busts in two columns and three rows. Front and profile facing right; profile facing left and '
                             'three-quarter facing right; three-quarter facing left and back of head.')
                intro = ' '.join(filter(None,[order, 'Complete heads, with headroom.', features.get('head',''), style]))
            elif key == 'body':
                intro = 'Full-length standing views. ' + state['character']['identity']
            elif key == 'clothing' and not any(p['id'] in overrides for p in cells) and features.get('outfit'):
                intro = f'Product photographs of the same unworn outfit laid flat on {background}. '
                sides = {'clothing_front': 'Front side up, showing the front openings.',
                         'clothing_back': 'Reverse side up. Show only the outside rear fabric and back seams. Front closures face the ground.'}
                for cell, entry in zip(cells, entries):
                    entry['caption'] = sides[cell['id']] + ' ' + entry['caption']
                intro += features['outfit']
            elif key in ('hands','feet') and key not in overrides:
                if detail_pair:
                    intro = f'Isolated matched pair, side by side and filling the frame on {background}.'
                else:
                    crop = 'hands cropped at the wrists' if key == 'hands' else 'feet cropped at the ankles or boot tops'
                    intro = f'Close-up detail of two {crop}. Both fill the frame on {background}.'
            else:
                intro = ''
            local = local_layout(entries,intro) if len(entries)>1 else ' '.join(filter(None,[intro,entries[0]['caption']]))
            area = ('percentage',(bottom-top)/height,(right-left)/width,(top+height/2)/height,(left+width/2)/width)
            conditioning.extend(conditioning_set_values(encode_text(local), {'area':area, 'strength':4.0, 'set_area_to_bounds':False}))
        return (conditioning,)
