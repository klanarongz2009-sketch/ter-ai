<!-- SPDX-License-Identifier: LicenseRef-TER-AI-1.0 -->

# lmstudio-pack: build-machine revalidation record (2026-12-06)

This note records a build-machine revalidation of `lmstudio-pack/` (TER-AI
LM Studio presets v6, MIT License) performed on **2026-12-06 03:31
Asia/Bangkok** on the staging clone of
`klanarongz2009-sketch/ter-ai` at commit `0c9a5a4`. It lives outside the
pack on purpose: nothing in `lmstudio-pack/` was changed, its version stays
v6, and no desktop test was performed.

## Verified results

- Pack files present in `lmstudio-pack/`: 27 (including `.gitignore`).
- `sha256sum -c CHECKSUMS_SHA256.txt`: 24/24 `OK`.
- Preset JSON files parsed successfully: 5/5. Names: TERAI1, TERAI11,
  TERAI1SML, IntentRouter 0.5B, IntentRouter 2B, matching
  `PACK_SPEC_EN.md`.
- Bash syntax check (`bash -n`): 2/2 (`install-presets.sh`,
  `desktop-check/test-endpoint.sh`).
- PowerShell scripts present with expected content: 2/2
  (`install-presets.ps1`, `desktop-check/test-endpoint.ps1`).
- Readme pair: `README.md` and `README_EN.md` are byte-identical, 59 lines
  each.
- Working tree clean at `0c9a5a4`; local HEAD matches `origin/main`.

## Known stale items in the pack (not changed here)

The pack's own `VALIDATION_REPORT_EN.md` still contains older numbers from
before later edits. Its file-size table lists `README_EN.md` as 2242 bytes
(actual 2515), `PACK_SPEC_EN.md` as 2162 (actual 2187), and
`LICENSE_NOTE_EN.md` as 535 (actual 453), and it says "17 files checked"
while `CHECKSUMS_SHA256.txt` now lists 24 entries. `README.md` (the
identical duplicate of `README_EN.md`) and `.gitignore` are not listed in
`CHECKSUMS_SHA256.txt`. Correcting these requires editing pack files and
regenerating checksums, so it is held for the version decision after
external desktop test results arrive.

## What this record does not prove

Build-machine checks say nothing about desktop behavior. Whether LM Studio
presets import, the Local Server endpoint answers, or OpenBot agents reply
as the runbook expects can only be established by the desktop runbook
(`lmstudio-pack/desktop-check/DESKTOP_RUNBOOK_EN.md`) and the filled
`lmstudio-pack/TEST_RESULTS_TEMPLATE_EN.md` from external testers. Until
those results return, do not claim the pack works on a desktop.
