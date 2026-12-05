# TER-AI on LM Studio + OpenBot: Desktop Runbook

Status: files in this pack are prepared and validated on the build machine.
They have NOT yet been tested on your desktop. The steps below are the
remaining checks to run on the desktop that will run LM Studio and OpenBot.

## 1. Place the model files

- Put each .gguf file in the LM Studio models folder so LM Studio lists it.
- TERAI1 and TERAI11 use the same Gemma 4 E2B GGUF weights.
- TERAI1SML and IntentRouter 0.5B use a Qwen2.5 0.5B GGUF.
- IntentRouter 2B uses the Gemma 4 E2B GGUF.

## 2. Import the presets

Run the installer for your system, or copy the five .preset.json files
manually:

- macOS / Linux: ~/.lmstudio/config-presets
- Windows: %USERPROFILE%\.lmstudio\config-presets

Reopen LM Studio and confirm five presets appear:
TERAI1, TERAI11, TERAI1SML, IntentRouter 0.5B, IntentRouter 2B.

Presets do not contain load settings. Set context length and GPU offload
per model in My Models.

## 3. Start the Local Server

1. Load one model in LM Studio.
2. Start the Local Server.
3. Confirm the endpoint is http://127.0.0.1:1234/v1

Run the endpoint check script for your system:

- macOS / Linux: bash desktop-check/test-endpoint.sh
- Windows PowerShell: .\desktop-check\test-endpoint.ps1

If your loaded model has a specific model ID, pass it as the first
argument to the script. The script first lists models, then sends one
small chat completion request.

## 4. Create the OpenBot agent

Use in a NEW agent creation in OpenBot, not in an existing Wabi chat.

1. Create a NEW agent in OpenBot.
2. Choose Custom OpenAI-compatible endpoint.
3. Enter http://127.0.0.1:1234/v1
4. Open the matching file in openbot-prompts/ and paste its system prompt.
5. Load only the matching model in LM Studio for that agent.

LM Studio presets do not transfer automatically through the API.

## 5. Test prompts and pass criteria

### TERAI1

Input: สวัสดีครับ ช่วยสรุปวิธีเปิด Local Server ใน LM Studio สั้นๆ ครับ

Pass: Thai answer, direct and concise, no claim to have run tools,
browsed or executed code.

### TERAI11

Input: สวัสดีครับ ช่วยสรุปวิธีเปิด Local Server ใน LM Studio สั้นๆ ครับ

Pass: Thai answer with natural Thai idioms, direct and concise.
This uses the same weights as TERAI1; only name and system prompt differ.

### TERAI1SML

Input: preset คืออะไร

Pass: Thai answer in short, simple sentences. Brief is preferred
over detailed. If unsure, it should say so plainly.

### IntentRouter 0.5B

Input: กรุณาช่วยเปิดไฟล์ให้หน่อยครับ

Pass: JSON only, no other text, in exactly this shape:
{"corrected_text": "...", "intent": "..."}
The corrected text must keep the original meaning, and the intent must
be one of the 15 TER-AI intents. Intent names are not listed in this
pack and must not be invented here.

### IntentRouter 2B

Input: กรุณาช่วยเปิดไฟล์ให้หน่อยครับ

Pass: same JSON-only rule as IntentRouter 0.5B.

## 6. Troubleshooting

- Endpoint does not respond: check the Local Server is started and the
  port is 1234. Use http://127.0.0.1:1234/v1
- Presets do not appear: check the config-presets folder path for your
  system, then reopen LM Studio.
- Model does not appear: check the .gguf file is in the LM Studio
  models folder and the file is complete.
- OpenBot answer does not follow the preset style: paste the system
  prompt from openbot-prompts/ into the OpenBot agent. API calls do
  not inherit the GUI preset.
- Router returns extra text: the system prompt was not pasted, or the
  loaded model is not the router model. Reload the correct model and
  paste the router system prompt again.
- Wrong behaviour for the agent: confirm the loaded model matches the
  agent file. Load one model at a time.

## 7. Done when

- Five presets appear in LM Studio.
- The endpoint script lists the loaded model and returns a completion.
- Each OpenBot agent answers according to its test pass criteria above.
- Record which model file and preset name were used for each agent.
