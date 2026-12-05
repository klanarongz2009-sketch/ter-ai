# Validation Report

Build machine checks only. Desktop behaviour on the user's machine has
not been tested yet; use TEST_RESULTS_TEMPLATE_EN.md to record it.

## Counts

- Pack files checked (excluding previous zip files): 17
- Preset JSON files parsed successfully: 5/5
- OpenBot prompt files with system prompt exactly matching their
  preset, endpoint http://127.0.0.1:1234/v1, NEW agent creation in
  OpenBot, and not in an existing Wabi chat: 5/5
- Bash scripts passing bash -n syntax check: 2/2
- PowerShell scripts checked for required content: 2/2
- Desktop runbook present with not-tested-on-desktop status and
  JSON-only router pass criteria: yes
- Spec, changelog, version and license note present: yes
- Pack version recorded as v6: yes

## Files

- terai1.preset.json (426 bytes)
- terai11.preset.json (463 bytes)
- terai1sml.preset.json (389 bytes)
- intent-router-0.5b.preset.json (518 bytes)
- intent-router-2b.preset.json (516 bytes)
- README_EN.md (2242 bytes)
- install-presets.sh (864 bytes)
- install-presets.ps1 (733 bytes)
- openbot-prompts/OPENBOT_PROMPTS_INDEX.md (835 bytes)
- openbot-prompts/openbot-intent-router-0.5b.md (1220 bytes)
- openbot-prompts/openbot-intent-router-2b.md (1212 bytes)
- openbot-prompts/openbot-terai1.md (937 bytes)
- openbot-prompts/openbot-terai11.md (1170 bytes)
- openbot-prompts/openbot-terai1sml.md (908 bytes)
- desktop-check/DESKTOP_RUNBOOK_EN.md (4239 bytes)
- desktop-check/test-endpoint.ps1 (657 bytes)
- desktop-check/test-endpoint.sh (562 bytes)
- PACK_SPEC_EN.md (2162 bytes)
- CHANGELOG_EN.md (776 bytes)
- LICENSE_NOTE_EN.md (535 bytes)
- VERSION.txt (200 bytes)

## Known limits

- Presets do not contain load settings such as context length or GPU
  offload. Set those per model in My Models.
- TERAI1.1 idiom handling in terai code is not included in the weights.
- Intent names for the 15 TER-AI intents are not listed in this pack
  and must not be invented here.
- This report does not establish that the pack works on the user's
  desktop. That requires the desktop runbook and results template.
