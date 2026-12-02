# MOSS-Image Character Sheet Designer v2.0.0

[日本語](README.ja.md)

## v2.0 downloads and setup

[SnapRef workflow (JSON)](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/releases/download/v2.0.0/MOSS-SnapRef-Character-Sheet.json) · [Designer ZIP](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/releases/download/v2.0.0/MOSS-Image-Character-Sheet-Designer-v2.0.0.zip) · [Previous version v1.0.1](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/releases/tag/v1.0.1) · [All versions](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/releases)

Both workflows use the diffusion model, text encoder and VAE. For the new reference workflow, add the three **SnapRef** entries. For the original workflow, use the **Text or Image** LoRA. Paths are relative to ComfyUI.

| Component / 種類 | Download | Destination / 配置先 |
|---|---|---|
| Diffusion model | [moss_image_sft_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/diffusion_models/moss_image_sft_int8_convrot.safetensors) | `models/diffusion_models/MOSS-Image/` |
| Text encoder / CLIP | [qwen3.5_9b_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/text_encoders/qwen3.5_9b_int8_convrot.safetensors) | `models/text_encoders/` |
| VAE | [full_encoder_small_decoder.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-small-decoder/resolve/main/full_encoder_small_decoder.safetensors) | `models/vae/` |
| Text or Image · LoRA | [lora_latest.safetensors](https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd/resolve/main/lora_latest.safetensors) | `models/loras/moss_image/` |
| SnapRef · LoRA | [8-steps-dmd2-lora.safetensors](https://huggingface.co/lodestones/Kromoss/resolve/main/8-steps-dmd2-lora.safetensors) | `models/loras/moss_image/` |
| SnapRef · Adapter | [snapref_moss_v1_pre1.safetensors](https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/resolve/main/snapref_moss_v1_pre1.safetensors) | `models/snapref_moss/` |
| SnapRef · Custom node | [ComfyUI-SnapRef-Moss](https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/tree/main/comfyui/ComfyUI-SnapRef-Moss) | `custom_nodes/ComfyUI-SnapRef-Moss/` |

Restart ComfyUI, reload the browser and open the JSON. On the main canvas select the adapter in **SnapRef Moss (Advanced) → adapter**. To try the reference alone, choose your image in **Load Image**, turn SnapRef on, turn the enhancer off and leave Character Profile empty.

Create character reference sheets from a text description or an image described by the MOSS text encoder. Based on the [H3 Character Sheet Designer](https://github.com/ukr8b3g-cmyk/H3-Character-Sheet-Designer) and [Qwen-Image 2.1 Character Sheet Designer](https://github.com/ukr8b3g-cmyk/Qwen-Image-2.1-Character-Sheet-Designer), with illustrated view selection, part prompts, styles and Auto/Manual layouts for up to **13 views**.

## Workflows in v2.0

**Generate with a visual reference.** Open the [SnapRef workflow](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/releases/download/v2.0.0/MOSS-SnapRef-Character-Sheet.json), choose a character image in Load Image, and use **SnapRef ON / OFF** to switch visual conditioning. Select up to 13 views in the Designer and run the workflow. The standard ComfyUI **Save Image** node writes the sheet as PNG.

1. In addition to the shared MOSS models above, place the entire [SnapRef Moss custom node folder](https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/tree/main/comfyui/ComfyUI-SnapRef-Moss) in `ComfyUI/custom_nodes/ComfyUI-SnapRef-Moss/`.
2. Place the [MOSS PRE1 adapter](https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/blob/main/snapref_moss_v1_pre1.safetensors) in `ComfyUI/models/snapref_moss/` and restart ComfyUI.
3. **SnapRef on, image-to-description off:** leave **Character Profile** empty to use the image alone. There is no trigger word. The Designer adds the selected views and layout. Enter an outfit only if you want to change it.
4. **SnapRef off:** use Character Profile or enable image-to-description to specify the character. With both switches off and the profile blank, the workflow generates from the selected views and layout alone. In older saved workflows, clear any sample outfit from Character Profile.
5. With both switches on, the Prompt Enhancer describes visible features from the same reference and supplies the appearance text instead of Character Profile. SnapRef also uses the pixels. For image-only conditioning, switch the enhancer off and clear Character Profile.

Built-in view prompts describe visible surfaces and screen direction. To request a medical illustration, enter the terminology in your own prompt. With both reference and appearance text disabled, each view can depict a different person.

**Generate from a description.** The [original workflow](examples/MOSS-Image%20Character%20Sheet%20Designer%20-%20Text%20or%20Image.json) accepts an appearance prompt or uses the MOSS encoder to describe an image. It works without installing SnapRef.

Describe **one character and their appearance only**. Include face, hair, proportions, clothing and accessories; leave backgrounds, scenery, unrelated objects and additional people out of Character Profile.

<img width="1774" height="818" alt="Clip_42" src="https://github.com/user-attachments/assets/d99a725b-136a-43ff-b7ae-acaa532cc127" />

## New in 1.0.1: editable view prompts

The **Prompts** tab after Settings lets you edit the MOSS base instruction for each of the 13 views. Select a view, edit its text, then use **Apply**. **Reset this prompt** restores that view's built-in instruction. An explicitly empty instruction is allowed; this clears only the base instruction, while connected input, applicable part prompts and settings are still added. Each instruction accepts up to **2,000 UTF-16 code units**.

Edits are saved per node with the workflow, restored on reload, and preserved after encoder feature analysis in both Layout JSON and Caption output. **Part prompts** adds appearance details; **Prompts** replaces a view's base instruction. The settings preview does not show the connected input or the final encoder-processed runtime prompt.

Existing workflows, node identifiers, display names (including **v1.0**), sockets, model selections and sampler settings are unchanged. Old workflows use the original defaults until edited. That release was **1.0.1**; the internal prompt compiler remains **moss-sheet-1.4.1**, a separate identifier. See [CHANGELOG](CHANGELOG.md).

## Installation

1. Use a recent [ComfyUI](https://github.com/Comfy-Org/ComfyUI) with MOSS-Image and native subgraph support. Tested: ComfyUI 0.43.0 / frontend 1.57.4.
2. Extract the release ZIP or clone this repository into `ComfyUI/custom_nodes/MOSS-Image-Character-Sheet-Designer`.
3. Install the files for your workflow from the table at the top. No additional Python packages are needed beyond the ComfyUI environment.
4. Restart ComfyUI normally and reload the browser.
5. Open [MOSS-Image Character Sheet Designer - Text or Image.json](examples/MOSS-Image%20Character%20Sheet%20Designer%20-%20Text%20or%20Image.json).

Find **MOSS-Image Character Sheet Designer v2.0** under `MOSS-Image/Character Sheet`. Generate Text, Switch and Seed are ComfyUI core nodes. Update ComfyUI if they are missing.

## Required models

Paths are relative to ComfyUI. The template uses these filenames and subfolders; adjust loader selections if your installation differs. Weights are not included or downloaded automatically.

Load CLIP type must be **`moss_image`**. The tested encoder supplies vision for Generate Text, so the template needs no separate CLIP Vision loader. Both example workflows start at LoRA strength **0.8**. See [OpenMOSS](https://github.com/OpenMOSS/MOSS-Image) and the [Comfy-Org model collection](https://huggingface.co/Comfy-Org/MOSS-Image).

## Text or image workflow

The template groups model loading, image description and sampling in a subgraph. The Designer stays outside for direct operation. The supplied template's node names, placement and settings are preserved.

1. **Text:** set the subgraph's `enable_prompt_enhancer` switch to **false** and enter a description in **Character Profile**. Image captioning is bypassed.
2. **Image:** select a file in **Load Image** and set `enable_prompt_enhancer` to **true**. Inside the subgraph, Generate Text describes the image after resizing its maximum dimension to 1024 pixels. Its prompt can contain a requested change; the connected system prompt provides description instructions.
3. Choose illustrated views or a preset. Optionally set part prompts, global style and Clothing shape.
4. Set the seed and run. Defaults: five views, no added global style, **Euler / simple, 8 steps, CFG 2, LoRA 0.8**.

**Describe the subject and outfit only. Leave backgrounds, scenery and unrelated objects out of Character Profile.** This node does not remove backgrounds or guarantee that background instructions are ignored. A selected background is a generation instruction, not a segmentation mask.

Try another seed when results vary; optionally compare CFG 3. It improved some tested clothing details but does not guarantee correct viewpoints. More steps add rendering time. These are project starting settings, not a universal optimum.

## Designer controls

| Control | Purpose |
|---|---|
| Illustrated cards | Six head views, three full-body views, front/back garments, hands and footwear: up to 13 panels |
| Presets | Common selections that can be customized |
| Auto / Manual | Auto scales the grouped layout within 1 / 1.5 / 2 / 4 MP; Manual retains requested dimensions |
| Clothing shape | Auto, pants, or skirt/robe; clothing panels always request garments alone, laid flat |
| Layout | Guide illustrations and panel positions; these are not generated images |
| Part prompts / Style | Details for selected parts and a global rendering style |
| Settings | Advanced options, warnings and saved JSON recovery |
| Prompts | Edit/reset each view's base instruction and inspect the settings preview |

UI language follows ComfyUI. State is saved per node and restored with the workflow. Invalid saved JSON is reported instead of silently replaced.

## Inputs, outputs and encoder reuse

| Socket | Type | Meaning |
|---|---|---|
| `prompt` input | STRING, optional | External subject/outfit description; no duplicate internal text box |
| `state_json` | Saved widget | View/layout/style settings managed by the UI |
| `prompt` output | STRING | Single-view caption or MOSS Layout JSON |
| `width`, `height` outputs | INT | Dimensions for EmptyFlux2LatentImage |

The external `prompt` accepts up to **2,000 UTF-16 code units** (an emoji typically counts as two). This is this extension's character limit, not a MOSS token limit. Overlong or invalid Unicode input is rejected before internal analysis and is never silently truncated.

Settings exposes saved JSON for recovery. Prompts shows editable base instructions and a settings preview, not the final runtime prompt. Neither preview includes the connected external prompt or encoder analysis. Edits are stored in optional `view_prompts`; no migration or rewiring is required. Keep a copy of an edited workflow before opening it in an older extension version that does not understand this field.

Connect `prompt` **directly to positive CLIPTextEncode**, and dimensions to EmptyFlux2LatentImage. Keep negatives in a separate CLIPTextEncode. The Designer has no negative output or visible CLIP input.

For clothing or three or more head views, the Designer reuses the MOSS CLIP connected to the downstream positive CLIPTextEncode. Native Generate Text extracts part-specific features before sheet compilation. No separate LLM model, download or external service is added. Single-view and working three/five/seven-view presets bypass internal analysis.

Image captioning and part analysis are separate operations; complex image-based sheets can use both. Warmed image captioning alone took roughly 3–6 seconds locally (about 6.3 seconds for the selected instruction). Loading, internal analysis and diffusion rendering are additional. ComfyUI can reuse cached analysis for seed changes while the cache remains valid. Performance varies by hardware and model state.

## Quality and troubleshooting

- Exact profiles, three-quarter views, head counts and all-13 layouts can still vary. Use 4 MP or fewer views when dense layouts lose detail.
- Garment extraction improved across tested subjects and seeds, but body/neck fragments, shape errors or changed clothing can remain. There is no Worn mode.
- Image descriptions lose information; unseen sides are inferred and lettering can change. This workflow does not perform direct image edits.
- If automatic feature extraction returns unusable JSON, the Designer keeps the original description and view instructions and reports the skipped extraction.
- Missing models/nodes: check paths above and update ComfyUI. Load Image's default filename is a placeholder; select your own image.
- Old saved character/outfit fields are retained for compatibility, but the connected prompt is authoritative. Legacy `clothing_mode` is removed during normalization. Move old negative-output connections to a separate encoder; connected links are not silently deleted.

For 1.0.1, Python **24** and JavaScript/DOM **9** tests passed. Chrome save/reload restoration and the live preview API were checked locally (ComfyUI 0.44.0 / frontend 1.57.6 / Python 3.12.12). Feature-analysis preservation was tested with controlled feature JSON, including empty outfit facts; no new encoder/GPU generation or visual-quality benchmark was run for this release. Earlier GPU comparisons are historical evidence, not a guarantee that edited prompts render as requested. Physical Windows IME and Nodes 2.0 acceptance are not claimed. See [validation](docs/TESTING.md).

## License

Original code and documentation use the scoped [MIT license](LICENSE). Artwork and third-party materials have separate rights: read [NOTICE.md](NOTICE.md). Model weights retain their authors' licenses; this repository does not grant model or generated-image rights.
