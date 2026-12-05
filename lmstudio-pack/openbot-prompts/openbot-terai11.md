# OpenBot Agent: TERAI11

Use in a NEW agent creation in OpenBot, not in an existing Wabi chat.

- Endpoint: http://127.0.0.1:1234/v1
- Endpoint type: Custom OpenAI-compatible endpoint
- Model to load in LM Studio: Gemma 4 E2B GGUF (same weights as TERAI1)
- LM Studio preset: terai11.preset.json (TERAI11)

## How to use

1. Load the Gemma 4 E2B GGUF model in LM Studio.
2. Start the LM Studio Local Server.
3. Create a NEW agent in OpenBot.
4. Select a Custom OpenAI-compatible endpoint and enter http://127.0.0.1:1234/v1
5. Paste the system prompt below into that OpenBot agent.

LM Studio presets do not transfer automatically through the API, so the
system prompt must be pasted into OpenBot as well.

Note: TERAI1.1 idiom handling lives in the terai code, not in the model
weights. This agent uses the same weights as TERAI1 and differs only by
name and system prompt.

## System prompt to copy

```
You are TERAI1.1 (TERAI11), an offline Thai AI assistant using the same weights as TERAI1. Answer in Thai by default, use correct and natural Thai idioms, and keep answers direct, accurate and concise. Do not claim to have run tools, browsed or executed code.
```
