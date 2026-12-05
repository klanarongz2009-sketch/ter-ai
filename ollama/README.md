# TER-AI models for Ollama

Three separate Modelfiles, one per TER-AI model id. They point at the GGUF
files terai already downloads on first use (SHA-256 checked, `~/.cache/terai/models`):

| Ollama name | Base weights | Notes |
|---|---|---|
| `terai1` | Gemma 4 E2B QAT Q4_0 GGUF (3.35 GB) | Thai chat, TERAI1 identity |
| `terai11` | Same Gemma 4 E2B GGUF as `terai1` | Thai essay/proverb identity; pack retrieval and essay pipeline stay in `terai terai11` |
| `terai1sml` | Qwen2.5-0.5B-Instruct Q2_K GGUF (415 MB) | Text-only, no vision |

```bash
ollama create terai1 -f ollama/Modelfile.terai1
ollama create terai11 -f ollama/Modelfile.terai11
ollama create terai1sml -f ollama/Modelfile.terai1sml
ollama run terai1
```

No weights are stored in this repository. The Gemma 4 and Qwen2.5 weights
remain Apache-2.0 (see NOTICE). Publishing to ollama.com/library needs a
separate request/approval; this folder is the self-serve route.

## IntentRouter (LLM) — opt-in, prompt-based

The shipped IntentRouter is still the 1.1 MB JSON model (15 intents, offline,
no runtime). These two Modelfiles are prompt-based LLM variants for Thai /
Thai-English typo correction + intent classification. They are not trained
weights and are not wired into `terai` router code yet.

| Ollama name | Base weights | Output |
|---|---|---|
| `intentrouter-0.5b` | Qwen2.5-0.5B-Instruct Q2_K GGUF (415 MB) | `{"intent": ..., "corrected": ..., "confidence": ...}` |
| `intentrouter-2b` | Gemma 4 E2B QAT Q4_0 GGUF (3.35 GB) | same JSON, temperature 0 |

```bash
ollama create intentrouter-0.5b -f ollama/Modelfile.intentrouter-0.5b
ollama create intentrouter-2b -f ollama/Modelfile.intentrouter-2b
```
