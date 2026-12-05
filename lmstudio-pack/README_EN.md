# TER-AI for LM Studio

Ready-to-import presets for LM Studio. Place the five .preset.json files in this folder into
~/.lmstudio/config-presets on macOS or Linux, or %USERPROFILE%\.lmstudio\config-presets on Windows,
then reopen LM Studio.

## External test group

Testing is coordinated in the Wabi group "TER-AI lmstudio-pack test":
https://wabi.ai/group/join/KsCwbxlwkhnWMt6xYPqpNXesOuxmA0Fiu8utmIXBZjQ

Join there to report results using TEST_RESULTS_TEMPLATE_EN.md. Desktop test has
not been done on the build machine yet.

## Files

- terai1.preset.json: TERAI1 chat preset for Gemma 4 E2B GGUF
- terai11.preset.json: TERAI1.1 chat preset, same weights as TERAI1, prompt only
- terai1sml.preset.json: small chat preset for Qwen2.5 0.5B GGUF
- intent-router-0.5b.preset.json: JSON-only router preset for Qwen2.5 0.5B
- intent-router-2b.preset.json: JSON-only router preset for Gemma 4 E2B

## OpenBot agent prompts

The openbot-prompts folder contains OPENBOT_PROMPTS_INDEX.md plus one file per agent:
openbot-terai1.md, openbot-terai11.md, openbot-terai1sml.md,
openbot-intent-router-0.5b.md and openbot-intent-router-2b.md. Each file is for a NEW
agent creation in OpenBot, not an existing Wabi chat, and contains the endpoint
http://127.0.0.1:1234/v1 plus the exact system prompt to paste.

## Desktop check

The desktop-check folder contains DESKTOP_RUNBOOK_EN.md plus endpoint test scripts
for bash and PowerShell. These steps have not yet been tested on your desktop;
run them on the machine that runs LM Studio and OpenBot.

## Final QA files

VALIDATION_REPORT_EN.md records build-machine checks only. CHECKSUMS_SHA256.txt
lists SHA-256 checksums for the pack files. TEST_RESULTS_TEMPLATE_EN.md is the
blank form to fill during the desktop runbook tests.

## Specification and release files

PACK_SPEC_EN.md records the model mapping, OS paths, endpoint and limits.
CHANGELOG_EN.md records pack changes from v1 to v6. VERSION.txt records the
pack version. This pack is released under the MIT License. See the LICENSE file
in this folder for the full license text.

## Use with OpenBot

Start the LM Studio Local Server and use http://127.0.0.1:1234/v1 as a Custom OpenAI-compatible
endpoint in OpenBot. API calls do not inherit the GUI preset, so paste the preset system prompt
into the OpenBot agent as well.

## Limits

Presets do not contain load settings such as context length or GPU offload. Set those per model
in My Models. TERAI1.1 idiom handling in terai code is not included in the weights.
