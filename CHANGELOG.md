# Changelog

## v2.0.1

- Correct which cheek is visible in both 45-degree portrait prompts and align view help with the selected screen direction.

## v2.0.0

### Downloads and setup / 導入

[SnapRef workflow (JSON)](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/releases/download/v2.0.0/MOSS-SnapRef-Character-Sheet.json) · [日本語の導入手順](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/blob/v2.0.0/README.ja.md) · [Previous release v1.0.1](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/releases/tag/v1.0.1) · [All versions](https://github.com/ukr8b3g-cmyk/MOSS-Image-Character-Sheet-Designer/releases)

Install the three shared models and the three SnapRef entries below. The Text or Image LoRA is for the original workflow. 参照画像版は共通モデル3点と表のSnapRef 3点を使用します。配置先はComfyUIからの相対パスです。

| Component / 種類 | Download | Destination / 配置先 |
|---|---|---|
| Diffusion model | [moss_image_sft_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/diffusion_models/moss_image_sft_int8_convrot.safetensors) | `models/diffusion_models/MOSS-Image/` |
| Text encoder / CLIP | [qwen3.5_9b_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/text_encoders/qwen3.5_9b_int8_convrot.safetensors) | `models/text_encoders/` |
| VAE | [full_encoder_small_decoder.safetensors](https://huggingface.co/black-forest-labs/FLUX.2-small-decoder/resolve/main/full_encoder_small_decoder.safetensors) | `models/vae/` |
| Text or Image · LoRA | [lora_latest.safetensors](https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd/resolve/main/lora_latest.safetensors) | `models/loras/moss_image/` |
| SnapRef · LoRA | [8-steps-dmd2-lora.safetensors](https://huggingface.co/lodestones/Kromoss/resolve/main/8-steps-dmd2-lora.safetensors) | `models/loras/moss_image/` |
| SnapRef · Adapter | [snapref_moss_v1_pre1.safetensors](https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/resolve/main/snapref_moss_v1_pre1.safetensors) | `models/snapref_moss/` |
| SnapRef · Custom node | [ComfyUI-SnapRef-Moss](https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/tree/main/comfyui/ComfyUI-SnapRef-Moss) | `custom_nodes/ComfyUI-SnapRef-Moss/` |

Restart ComfyUI, reload the browser and choose the adapter in **SnapRef Moss (Advanced)** on the main canvas. Select a reference in **Load Image**. To use only the image, enable SnapRef, disable the Prompt Enhancer and leave Character Profile blank.

### Changes

- Allow empty or disconnected appearance prompts with SnapRef on or off. The SnapRef example starts with an empty character profile.

- Generate MOSS character sheets with optional SnapRef Moss PRE1 visual conditioning. Choose up to 13 views. The original text or image-to-description workflow remains available.
- Keep side views focused on the visible outfit and screen direction.
- Improve hand and foot detail framing, distinguish the front and back of unworn garments, and share hand and footwear descriptions across full-body and detail panels.
- Load your reference image and use the SnapRef switch in the included workflow. The output uses the standard ComfyUI Save Image (PNG) node.

## v1.0.1

- Add the Prompts tab with 13 editable MOSS base instructions, Apply, per-view Reset and settings preview in English/Japanese.
- Save optional per-view overrides with workflows, including explicit empty strings; restore on reload and validate the 2,000 UTF-16-unit limit.
- Preserve edits through feature extraction, including empty outfit facts, in both Layout JSON and Caption output.
- Keep unedited defaults, existing workflows, node identifiers/display names, sockets and model/sampling settings unchanged. Display names retain v1.0; package metadata is 1.0.1.
- Python24 / JavaScript DOM9 pass; local Chrome persistence and live preview API checked. Feature preservation uses controlled feature JSON. No new encoder/GPU quality benchmark; garment fragments, repeated/missing views and image-to-text information loss remain possible.

## v1.0

- Keep one user-facing Text or Image workflow in examples and attach it to this Release.
- Keep runtime defaults in contracts/default_state.json and move the five required regression fixtures into tests/fixtures; remove unused example data and obsolete local templates.
- Explain text input and image-to-description-to-T2I generation prominently in both READMEs, with current model filenames and download URLs. Preserve the user-added README images.
- Align package, node display and UI version labels to 1.0. Node identifiers, sockets, generation logic and workflow settings remain unchanged.
- Retain the v0.2.1 fixes and visual limitations below. Internal prompt compiler remains moss-sheet-1.4.1.

## v0.2.1

- Preserve explicit garment part prompts and clothing shape when extracted outfit facts are empty, including clothing-only sheets.
- Use actual computed layouts for all-13 summaries and retain per-panel positions in Caption output through shared serialization.
- Reject invalid Unicode and external prompts over 2,000 UTF-16 units before feature analysis, reporting the prompt input.
- Align Footwear off with preserving described socks/tights; correct Settings documentation.
- Add six targeted regressions: Python21 and DOM8 pass, 10 existing preset/input results remain identical. Two GPU smoke images saved successfully.
- Known limits remain: garment head/body fragments, extra heads and repeated viewpoints. Empty-string model-output frequency and a new multi-seed quality benchmark were not measured.

Internal prompt compiler: moss-sheet-1.4.1. UI, sockets and workflow node names are unchanged.

## v0.2.0

- Initial public release: MOSS-specific character-sheet designer and text/image subgraph workflow.
- Illustrated 13-view selection, compact controls, grouped Auto layout, part prompts, styles and saved state.
- Existing MOSS encoder reuse for selected head/clothing descriptions; working simpler presets retain their existing path.
- Garments-only clothing instructions, without Worn mode or an extra visible CLIP socket.
- English/Japanese setup and usage, model URLs, image-to-description regeneration explanation and explicit visual limitations.

Package version v0.2.0 and internal prompt compiler revision moss-sheet-1.4.0 are separate identifiers.
