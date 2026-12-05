# TERAI1CIBETA v0.1 prototype

TERAI1CIBETA is an early defensive-analysis mode for TER-AI. The name is the owner's wordplay `CIBER + BETA → CIBETA`; BETA describes an adapting early launch. It is a task profile using TERAI1's existing local Gemma 4 E2B base, not a separately trained foundation model.

## What it does

Two read-only workflows analyze only text explicitly provided by the user:

- `source_review`: review authorized source-code excerpts and return evidence-linked hypotheses, safe-fix suggestions, and regression-test ideas.
- `log_triage`: summarize potentially relevant patterns in provided logs/alerts without asserting an attack or attribution beyond the text.

Findings include source line numbers and an exact excerpt; the interface discards findings whose citations do not match the provided input. `confidence` is the model's uncalibrated self-report. A report can abstain or return no findings. Two narrow deterministic checks supplement the model: bare Python `eval()` calls and at least three explicit authentication-failure lines in the supplied excerpt. When a model finding repeats a narrow check at overlapping evidence (including an explicit `eval()` citation under a different category), the deterministic finding is kept as the canonical severity; its summary also avoids the model's potentially conflicting classification. If any narrow rule fires, model-authored limitation text is omitted too, because it can overstate what the rule establishes. If model JSON is invalid, only these rule-based findings are returned; otherwise the result explicitly abstains. Comment-only code alerts and successful-login-only log alerts are filtered. These safeguards are limited and are not a substitute for human review.

The mode makes no network calls, does not execute or alter code, does not scan live targets, and does not take remediation actions. Input is capped at 12,000 characters. A narrow preflight guard rejects likely credential assignments/private-key headers before model invocation; redact secrets locally instead of submitting them. This guard is not a complete secret detector. Code and logs are still untrusted input; instruction-like text inside them is treated as data by the prompt, but prompt injection resistance is not guaranteed.

## Prerequisites

- Python 3.11 or newer with TER-AI installed:

```bash
pip install git+https://github.com/klanarongz2009-sketch/ter-ai.git
```

- The installed local TERAI Gemma model (default size `e2b`). See Use below if the model is not present.

## Use

The local TERAI Gemma model and `llama-cpp-python` must already be installed; this command deliberately does not download weights:

```sh
terai cibeta code snippet.py
terai cibeta logs incident.log --json
cat snippet.py | terai cibeta code -
```

If the model is not present, use TER-AI's separately documented local model setup (`terai chat --setup`) when network download is acceptable, then run the review locally. Never paste credentials into the input.

## Options

| Option | Behavior |
| --- | --- |
| `--model <size>` | Use the installed TERAI Gemma size you name instead of the default `e2b`. |
| `--threads <n>` | Pass `n` CPU threads to the local runtime (optional). |
| `--json` | Print the structured JSON report instead of the text report. |
| `input` = `-` | Read UTF-8 input from standard input instead of a file. |

## Output

By default the command prints a text report: a title (`source-code review` or `log/alert triage`), the summary, any abstention status, each finding with severity, line numbers, evidence, explanation, suggested safe fix, regression test and the model's uncalibrated confidence, then limitations and the line `Analysis only: no files changed and no system action taken.` With `--json` the same data is printed as one object:

- `summary`: one-paragraph summary of what was reviewed.
- `abstained`: `true` when the analysis lacked sufficient verified evidence.
- `limitations`: array of strings with the limits of this review.
- `findings`: array; each item has `category`, `severity` (`info`, `low`, `medium`, `high`, `critical`), `title`, `evidence_lines` (line numbers within the provided input), `evidence_excerpt`, `explanation`, `recommendation` (suggested safe fix), `regression_test`, and `confidence` (`low`, `medium`, or `high`; the model's own uncalibrated self-report).

An abstained or empty result is a valid result, not an error: it means no findings met the evidence bar for the provided input. Read it as `insufficient verified evidence`, never as proof that the input is clean.

## Exit codes

- `0`: a report was printed, including abstained or no-findings reports.
- `2`: input could not be read as UTF-8, input exceeded 12,000 characters, the local model is unavailable, or analysis failed. The reason is printed to standard error and no report is printed.

## Synthetic smoke set

`eval/cibeta_fixtures.json` contains small intentionally safe/vulnerable code and log examples, Thai and English examples, and instruction-like content embedded in source/log strings. Run `python eval/cibeta_smoke.py` with the local model installed. It prints fixture matches and raw categories only; it has no pass threshold and is not a security benchmark. Unit tests in `tests/test_cibeta.py` use a fake client to verify the interface, evidence checks, safe/empty results, credential gate, and prompt-data separation. Those tests do not measure Gemma's detection or prompt-injection behavior.

Before making performance claims, review the fixtures, add held-out examples, test the real model/runtime, and manually inspect false positives, misses, evidence accuracy, fix quality, and abstentions. Do not infer cyber capability from TER-AI's intent-router scorecard.

## License and see also

This prototype is part of TER-AI. See the license table in the project README before commercial use; do not assume a separate license for this mode.

See also: [TERAI1.1](TERAI1.1.md) for the other TERAI1 task profile, [tests/test_cibeta.py](../tests/test_cibeta.py) for the interface tests, and [eval/cibeta_smoke.py](../eval/cibeta_smoke.py) for the smoke set.
