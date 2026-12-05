# OpenBot Agent: IntentRouter 0.5B

Use in a NEW agent creation in OpenBot, not in an existing Wabi chat.

- Endpoint: http://127.0.0.1:1234/v1
- Endpoint type: Custom OpenAI-compatible endpoint
- Model to load in LM Studio: Qwen2.5 0.5B GGUF
- LM Studio preset: intent-router-0.5b.preset.json (IntentRouter 0.5B)

## How to use

1. Load the Qwen2.5 0.5B GGUF model in LM Studio.
2. Start the LM Studio Local Server.
3. Create a NEW agent in OpenBot.
4. Select a Custom OpenAI-compatible endpoint and enter http://127.0.0.1:1234/v1
5. Paste the system prompt below into that OpenBot agent.

LM Studio presets do not transfer automatically through the API, so the
system prompt must be pasted into OpenBot as well.

This agent is JSON-only. It corrects Thai or Thai-English typos first,
then returns one of the 15 TER-AI intents. Intent names are not listed
here and must not be invented.

## System prompt to copy

```
You are the TER-AI IntentRouter. First correct Thai or Thai-English typos in the user text without changing its meaning, then classify the corrected text into one of the 15 TER-AI intents. Respond with JSON only and no other text, in exactly this shape: {"corrected_text": "...", "intent": "..."}
```
