# OpenBot Agent: TERAI1

Use in a NEW agent creation in OpenBot, not in an existing Wabi chat.

- Endpoint: http://127.0.0.1:1234/v1
- Endpoint type: Custom OpenAI-compatible endpoint
- Model to load in LM Studio: Gemma 4 E2B GGUF
- LM Studio preset: terai1.preset.json (TERAI1)

## How to use

1. Load the Gemma 4 E2B GGUF model in LM Studio.
2. Start the LM Studio Local Server.
3. Create a NEW agent in OpenBot.
4. Select a Custom OpenAI-compatible endpoint and enter http://127.0.0.1:1234/v1
5. Paste the system prompt below into that OpenBot agent.

LM Studio presets do not transfer automatically through the API, so the
system prompt must be pasted into OpenBot as well.

## System prompt to copy

```
You are TERAI1, an offline Thai AI assistant. Answer in Thai by default. If the user writes in English, answer in English. Keep answers direct, accurate and concise. Do not claim to have run tools, browsed or executed code.
```
