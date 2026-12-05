# LM Studio Pack — External Tester Short Form

Fill this once on the test machine and paste into the GitHub issue template `LM Studio pack test result` or the Wabi group. Omit any field that does not apply; do not paste secrets, API keys, or private paths.

## Your setup
- Date (YYYY-MM-DD HH:MM UTC):
- OS and version:
- LM Studio version:
- OpenBot version:
- Pack version / commit (VERSION.txt + `git rev-parse --short HEAD`):
- Checksum result (`sha256sum -c CHECKSUMS_SHA256.txt`): pass / fail — output if fail:

## Models and endpoint
- Models folder / config-presets folder (local paths only, no personal data):
- Local Server: http://127.0.0.1:1234/v1 — started (yes/no):
- Loaded model IDs (copy exactly from `GET /v1/models`):

| Check | Pass/Fail | Notes |
|---|---|---|
| `GET /v1/models` lists loaded model | | |
| `POST /v1/chat/completions` returns a completion | | |

## Preset + agent results
| Preset / Agent | Loaded? | Result (pass/fail) | Notes |
|---|---|---|---|
| TERAI1 | | | |
| TERAI11 | | | |
| TERAI1SML | | | |
| IntentRouter 0.5B | | | |
| IntentRouter 2B | | | |

## Issues found
For each issue give exact steps and error text:
1. Steps to reproduce:
2. Error output (verbatim):
3. Troubleshooting tried / result:

## Overall
- All five presets appear in LM Studio (yes/no):
- All five agent tests pass (yes/no):
- Ready to use in OpenBot (yes/no):
- Privacy check: report contains no passwords, keys, private paths or personal data (yes/no):
- Notes:

Reference pack: https://github.com/klanarongz2009-sketch/ter-ai/tree/main/lmstudio-pack
Runbook: https://github.com/klanarongz2009-sketch/ter-ai/blob/main/lmstudio-pack/desktop-check/DESKTOP_RUNBOOK_EN.md
Tester guide: https://github.com/klanarongz2009-sketch/ter-ai/blob/main/docs/LMSTUDIO-PACK-TESTER-GUIDE.md
