"""LLM typo correction for the intent router (replaces the rule table).

The former rule-based typo correction (data/typo_pairs.json: context regex
rules + known typo pairs) has been removed. Correction is now done by a
local LLM (Gemma 4 E2B / Qwen2.5 0.5B via llama-cpp-python or Ollama) with
no fixed pairs. The 1.1 MB JSON classifier (model.json, 15 intents) still
does intent classification on the corrected text; this module only fixes
Thai / Thai-English spelling before classification.

    >>> correct_with_llm('เส็ดหรือยัง', client=lambda *a, **k: 'เสร็จหรือยัง')
    'เสร็จหรือยัง'

No weights are bundled: the LLM downloads on first use (see brain.local /
sankpup.gemma), exactly like TERAI1. Without an LLM client, correction is
unavailable and route_with_llm() raises LLMCorrectionUnavailable instead of
silently using rules.
"""

from __future__ import annotations

import json
import re

LLM_CORRECT_SYSTEM = (
    "คุณคือตัวแก้คำผิดภาษาไทย/ไทย-อังกฤษของ TER-AI รันในเครื่องแบบ offline "
    "ตอบด้วยข้อความที่แก้แล้วเท่านั้น ไม่ใส่อธิบาย ไม่ใส่ JSON ไม่ใส่ markdown "
    "แก้เฉพาะคำผิดที่เห็นชัด อย่าเปลี่ยนความหมาย อย่าเติมคำ อย่าแปลภาษา "
    "ถ้าไม่แน่ใจให้คงข้อความเดิม"
)

_JSON = re.compile(r'\{.*\}', re.S)


class LLMCorrectionUnavailable(RuntimeError):
    """Raised when no LLM client is available for typo correction."""


def _parse_corrected(raw: str, original: str) -> str:
    """Accept plain text or a JSON object with a corrected field; else original."""
    text = (raw or "").strip()
    if not text:
        return original
    if text.startswith("{"):
        try:
            data = json.loads(text)
            if isinstance(data, dict) and isinstance(data.get("corrected"), str) and data["corrected"].strip():
                return data["corrected"].strip()
        except (ValueError, TypeError):
            pass
        m = _JSON.search(text)
        if m:
            try:
                data = json.loads(m.group(0))
                if isinstance(data, dict) and isinstance(data.get("corrected"), str) and data["corrected"].strip():
                    return data["corrected"].strip()
            except (ValueError, TypeError):
                pass
    # Strip a single pair of surrounding quotes if the model added them.
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        text = text[1:-1].strip()
    return text or original


def correct_with_llm(text: str, client=None, lm=None, model: str | None = None) -> str:
    """Return LLM-corrected text.

    ``client``: callable(messages, **kw) -> str (test hook / Ollama adapter).
    ``lm``: a LocalLM-like object with .chat(messages, ...) -> str.
    If neither is given, try LocalLM (llama-cpp-python; downloads on first
    use). Raises LLMCorrectionUnavailable when no LLM is available.
    """
    original = (text or "").strip()
    if not original:
        return original
    messages = [
        {"role": "system", "content": LLM_CORRECT_SYSTEM},
        {"role": "user", "content": original},
    ]
    raw = None
    if client is not None:
        raw = client(messages)
    elif lm is not None:
        raw = lm.chat(messages, max_tokens=256, temperature=0)
    else:
        try:
            from .brain.local import LocalLM

            raw = LocalLM(model=model, threads=None).chat(messages, max_tokens=256, temperature=0)
        except Exception as exc:  # noqa: BLE001 - unavailable LLM is not a silent rule fallback
            raise LLMCorrectionUnavailable(f"LLM typo correction unavailable: {exc}") from exc
    if not isinstance(raw, str):
        raw = str(raw or "")
    return _parse_corrected(raw, original)


def route_with_llm(text: str, top: int = 3, client=None, lm=None, model: str | None = None) -> dict:
    """LLM-correct ``text``, then classify with the bundled JSON router.

    Returns the IntentModel.predict() dict plus ``corrected`` and
    ``correction`` ('llm') keys. Raises LLMCorrectionUnavailable when no
    LLM client is available; never falls back to rule-based correction.
    """
    from .model import IntentModel

    corrected = correct_with_llm(text, client=client, lm=lm, model=model)
    result = IntentModel.load().predict(corrected, top=top)
    result["corrected"] = corrected
    result["correction"] = "llm"
    return result
