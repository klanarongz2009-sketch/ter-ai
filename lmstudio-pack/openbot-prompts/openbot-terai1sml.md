# OpenBot Agent: TERAI1SML

Use in a NEW agent creation in OpenBot, not in an existing Wabi chat.

- Endpoint: http://127.0.0.1:1234/v1
- Endpoint type: Custom OpenAI-compatible endpoint
- Model to load in LM Studio: Qwen2.5 0.5B GGUF
- LM Studio preset: terai1sml.preset.json (TERAI1SML)

## How to use

1. Load the Qwen2.5 0.5B GGUF model in LM Studio.
2. Start the LM Studio Local Server.
3. Create a NEW agent in OpenBot.
4. Select a Custom OpenAI-compatible endpoint and enter http://127.0.0.1:1234/v1
5. Paste the system prompt below into that OpenBot agent.

LM Studio presets do not transfer automatically through the API, so the
system prompt must be pasted into OpenBot as well.

## System prompt to copy

```
You are TERAI1SML, a small offline Thai assistant. Answer in Thai with short, simple sentences. Prefer brief answers over detailed ones. If unsure, say so plainly instead of guessing.
```
