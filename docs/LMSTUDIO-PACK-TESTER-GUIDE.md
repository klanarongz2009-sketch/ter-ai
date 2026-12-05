<!-- SPDX-License-Identifier: LicenseRef-TER-AI-1.0 -->

# LM Studio Pack: Tester Guide

Status of `lmstudio-pack/` (TER-AI LM Studio presets v6, MIT License): the files
are prepared and validated on the build machine only. Desktop testing has
**not** been done by the maintainer yet. This guide helps external testers run
the desktop check and report results. It does not replace the pack's own
documents.

Canonical pack files:

- Pack overview: [`lmstudio-pack/README.md`](../lmstudio-pack/README.md)
- Desktop steps: [`lmstudio-pack/desktop-check/DESKTOP_RUNBOOK_EN.md`](../lmstudio-pack/desktop-check/DESKTOP_RUNBOOK_EN.md)
- Blank results form: [`lmstudio-pack/TEST_RESULTS_TEMPLATE_EN.md`](../lmstudio-pack/TEST_RESULTS_TEMPLATE_EN.md)
- Test group: [TER-AI lmstudio-pack test](https://wabi.ai/group/join/KsCwbxlwkhnWMt6xYPqpNXesOuxmA0Fiu8utmIXBZjQ)
- GitHub reporting: the "LM Studio pack test result" issue template in this
  repository (`.github/ISSUE_TEMPLATE/lmstudio-pack-test-result.yml`)

## What is in the pack

27 files total in `lmstudio-pack/`:

| Group | Files |
|---|---|
| Presets | `terai1.preset.json`, `terai11.preset.json`, `terai1sml.preset.json`, `intent-router-0.5b.preset.json`, `intent-router-2b.preset.json` |
| Install scripts | `install-presets.sh` (macOS/Linux), `install-presets.ps1` (Windows) |
| OpenBot prompts | `openbot-prompts/OPENBOT_PROMPTS_INDEX.md` plus one file per agent (5 files) |
| Desktop check | `DESKTOP_RUNBOOK_EN.md`, `test-endpoint.sh`, `test-endpoint.ps1` |
| QA records | `VALIDATION_REPORT_EN.md`, `CHECKSUMS_SHA256.txt` (24 lines), `TEST_RESULTS_TEMPLATE_EN.md` |
| Spec and release | `PACK_SPEC_EN.md`, `CHANGELOG_EN.md`, `VERSION.txt`, `LICENSE_NOTE_EN.md`, `LICENSE` |
| Readme | `README.md` and `README_EN.md` (identical pair) |

Model weights (`.gguf` files) are **not** included. Model mapping:

| Preset | Base model |
|---|---|
| TERAI1 | Gemma 4 E2B GGUF |
| TERAI11 | Gemma 4 E2B GGUF, same weights as TERAI1 |
| TERAI1SML | Qwen2.5 0.5B GGUF |
| IntentRouter 0.5B | Qwen2.5 0.5B GGUF |
| IntentRouter 2B | Gemma 4 E2B GGUF |

## Before you test

- [ ] Clone or download the repository and open the `lmstudio-pack/` folder.
- [ ] Verify file integrity (macOS/Linux):

```bash
cd lmstudio-pack
sha256sum -c CHECKSUMS_SHA256.txt
```

Expected: 24 lines, all `OK`. Record the result; you will need it in your
report. On Windows, use any SHA-256 tool and note which one you used.

- [ ] Confirm you have the five `.preset.json` files listed above.
- [ ] Place each `.gguf` file in the LM Studio models folder so LM Studio lists
  it. Note the exact file name per preset for your report (file size is
  optional in the template but helpful).
- [ ] Note your environment now: OS and version, LM Studio version, OpenBot
  version. The results template asks for all three.

## Run the desktop check

Follow the runbook section by section. The order matters:

1. **Import presets.** Run `install-presets.sh` (macOS/Linux) or
   `install-presets.ps1` (Windows), or copy the five preset files to
   `~/.lmstudio/config-presets` (macOS/Linux) or
   `%USERPROFILE%\.lmstudio\config-presets` (Windows). Reopen LM Studio and
   confirm all five presets appear in the Preset dropdown: TERAI1, TERAI11,
   TERAI1SML, IntentRouter 0.5B, IntentRouter 2B. Presets carry no load
   settings: set context length and GPU offload per model in My Models.
2. **Start the Local Server.** Load one model, start the Local Server, and
   confirm the endpoint is `http://127.0.0.1:1234/v1`.
3. **Run the endpoint script.** Run
   `bash desktop-check/test-endpoint.sh` (macOS/Linux) or
   `.\desktop-check\test-endpoint.ps1` (Windows PowerShell). With no
   argument it lists models only. To send the test completion, rerun it with
   the loaded model ID as the first argument.
4. **Find your model ID.** From the `/v1/models` output of step 3, copy the
   exact `id` value of the loaded model. You need it as the script argument
   and in your report. Do not guess it from the file name.
5. **Create the OpenBot agents.** For each agent, create a **new** agent in
   OpenBot (not an existing chat), choose the Custom OpenAI-compatible
   endpoint, enter `http://127.0.0.1:1234/v1`, and paste the system prompt
   from the matching file in `openbot-prompts/`. Load only the matching
   model in LM Studio for that agent, one model at a time. Presets do not
   transfer through the API, so the prompt must be pasted as well.
6. **Run the five test prompts.** Use the runbook section 5 inputs and pass
   criteria exactly. For the two IntentRouters, the pass rule is JSON only
   in the shape `{"corrected_text": "...", "intent": "..."}`. Intent names
   are not listed in this pack; do not invent them, just report what the
   model returned.

## Report your result

Fill `TEST_RESULTS_TEMPLATE_EN.md` completely, or open a GitHub issue with
the "LM Studio pack test result" template, or post the same content in the
test group. A complete report includes:

- Date in `YYYY-MM-DD HH:MM:SS UTC` format, OS, LM Studio version, OpenBot
  version, pack version/commit, and checksum result.
- Environment: Local Server address, started yes/no, loaded model ID.
- Per preset: GGUF file name, loaded yes/no.
- Endpoint test: both checks, pass or fail.
- Per agent: prompt file used, pass or fail, short observed answer summary.
- Issues: symptom, agent or preset, troubleshooting tried, result.
- Overall: all five presets present, all five agent tests pass, ready for
  OpenBot, notes.

**Never paste API keys, tokens, chat IDs, phone numbers or other personal
data** into a report, screenshot or log. Remove them first.

## FAQ and troubleshooting supplement

This section restates the runbook troubleshooting in checklist form and adds
only the steps needed to collect a useful report. It adds no claim about
desktop behavior beyond what the runbook states.

- **The endpoint script prints nothing or an empty body.** The Local Server
  is probably not running, or the port is not 1234. Start the Local Server
  first, confirm the address is `http://127.0.0.1:1234/v1`, then rerun the
  script. Paste exactly what the script printed (even if empty) into your
  report; "no output" is useful evidence.
- **The endpoint script lists models but the completion call fails.** Check
  that the model ID argument matches the `id` from the `/v1/models` output
  exactly, including case. One model at a time: load only the model for the
  agent you are testing.
- **Presets do not appear.** Check the `config-presets` folder path for your
  system, confirm the five `.preset.json` files are really there, then
  reopen LM Studio.
- **A model does not appear.** Confirm the `.gguf` file is in the LM Studio
  models folder and the download is complete. Record the file name and size
  in the report.
- **The OpenBot answer does not follow the preset style.** The system prompt
  was probably not pasted, or the wrong prompt file was used. Open the
  matching `openbot-prompts/` file and paste its system prompt into the
  OpenBot agent. API calls do not inherit the GUI preset.
- **The router returns extra text.** The router system prompt was not
  pasted, or the loaded model is not the router model. Reload the correct
  model and paste the router system prompt again. Report the raw output.
- **Behavior is wrong for the agent.** Confirm the loaded model matches the
  agent file, and that only one model is loaded at a time.

## Limits

- Presets contain system prompts and inference parameters only. Load
  settings such as context length and GPU offload are set per model in
  My Models.
- TERAI1.1 idiom handling in terai code is not included in the weights.
  TERAI11 uses the same weights as TERAI1; only the name and system prompt
  differ.
- The 15 TER-AI intent names are not listed in this pack and must not be
  invented here.
- This pack is released under the MIT License. See
  [`lmstudio-pack/LICENSE`](../lmstudio-pack/LICENSE). Upstream model and
  project terms apply separately to any weights, code or documentation
  used with these presets.
