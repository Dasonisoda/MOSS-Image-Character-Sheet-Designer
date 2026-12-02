__version__ = '2.0.0'
from .moss_image_character_sheet.node import MOSSImageCharacterSheetDesigner, MOSSComposeScopedSheet
from .moss_image_character_sheet.preview import register_preview
from .moss_image_character_sheet.panel_conditioning import MOSSImageSheetPanelConditioning

NODE_CLASS_MAPPINGS={'MOSSImageCharacterSheetDesigner':MOSSImageCharacterSheetDesigner,'_MOSSComposeScopedSheet':MOSSComposeScopedSheet}
NODE_CLASS_MAPPINGS['MOSSImageSheetPanelConditioning']=MOSSImageSheetPanelConditioning
NODE_DISPLAY_NAME_MAPPINGS={'MOSSImageCharacterSheetDesigner':'MOSS-Image Character Sheet Designer v2.0'}
WEB_DIRECTORY='./web'
register_preview()
