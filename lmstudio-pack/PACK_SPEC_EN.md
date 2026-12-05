# Pack Specification

Pack: lmstudio-terai-pack v6
Date: 2026-12-05
Purpose: LM Studio presets and OpenBot agent prompts for TER-AI variants,
plus install scripts, desktop runbook and QA records. Model weights
(.gguf files) are not included.

## Model mapping

| Preset file | Preset name in LM Studio | Base model |
|---|---|---|
| terai1.preset.json | TERAI1 | Gemma 4 E2B GGUF |
| terai11.preset.json | TERAI11 | Gemma 4 E2B GGUF, same weights as TERAI1 |
| terai1sml.preset.json | TERAI1SML | Qwen2.5 0.5B GGUF |
| intent-router-0.5b.preset.json | IntentRouter 0.5B | Qwen2.5 0.5B GGUF |
| intent-router-2b.preset.json | IntentRouter 2B | Gemma 4 E2B GGUF |

TERAI11 differs from TERAI1 only by preset name and system prompt.
TERAI1.1 idiom handling in terai code is not included in the weights.

## Operating requirements

- LM Studio preset folder, macOS / Linux: ~/.lmstudio/config-presets
- LM Studio preset folder, Windows: %USERPROFILE%\.lmstudio\config-presets
- LM Studio Local Server endpoint: http://127.0.0.1:1234/v1
- OpenBot endpoint type: Custom OpenAI-compatible endpoint
- OpenBot platforms from project documentation: macOS 13 and above,
  Windows 10 and above, Linux x64/arm64 AppImage

Load settings such as context length and GPU offload are not stored in
the presets. Set them per model in My Models.

## Usage rule

OpenBot prompt files in openbot-prompts/ are for a NEW agent creation
in OpenBot, not for an existing Wabi chat. LM Studio presets do not
transfer automatically through the API, so paste the system prompt
from the matching OpenBot file into the OpenBot agent.

## Limits

- Presets contain system prompts and inference parameters only.
- IntentRouter system prompts require JSON-only output in the shape
  {"corrected_text": "...", "intent": "..."}. The 15 intent names are
  not listed in this pack and must not be invented here.
- Build-machine checks are recorded in VALIDATION_REPORT_EN.md.
  Desktop behaviour has not been tested yet. Record desktop results
  in TEST_RESULTS_TEMPLATE_EN.md after running DESKTOP_RUNBOOK_EN.md.
- This pack is released under the MIT License. See the LICENSE file
  in this folder for the full license text.
