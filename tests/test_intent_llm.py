"""LLM typo correction replacing the rule table (no real model loaded)."""
import pytest

from terai_router.intent_llm import (
    LLMCorrectionUnavailable,
    correct_with_llm,
    route_with_llm,
)


def test_correct_with_fake_client():
    out = correct_with_llm('เส็ดหรือยัง', client=lambda messages: 'เสร็จหรือยัง')
    assert out == 'เสร็จหรือยัง'


def test_correct_accepts_json_from_client():
    out = correct_with_llm('ท่า AGENT', client=lambda messages: '{"intent": "thanks", "corrected": "ถ้า AGENT", "confidence": 0.9}')
    assert out == 'ถ้า AGENT'


def test_correct_empty_and_blank():
    assert correct_with_llm('  ', client=lambda messages: 'x') == ''


def test_route_with_llm_corrections_then_classifies():
    r = route_with_llm('เส็ดหรือยัง', client=lambda messages: 'เสร็จหรือยัง')
    assert r['corrected'] == 'เสร็จหรือยัง'
    assert r['correction'] == 'llm'
    assert r['intent'] == 'status'


def test_route_llm_flag_delegates():
    from terai_router import route

    r = route('เส็ดหรือยัง', llm=True, client=lambda messages: 'เสร็จหรือยัง')
    assert r['corrected'] == 'เสร็จหรือยัง'
    assert r['correction'] == 'llm'
    assert r['intent'] == 'status'


def test_route_default_offline():
    from terai_router import route

    r = route('ทำต่อ')
    assert r['intent'] == 'go_on'


def test_no_client_no_silent_rule_fallback(monkeypatch):
    # Without a client and without llama-cpp, correction must fail loudly,
    # never fall back to the removed rule table.
    import terai_router.brain.local as L

    monkeypatch.setattr(L.G, 'llama_cpp_available', lambda: False)
    monkeypatch.setattr(L.LocalLM, 'chat', lambda *a, **k: (_ for _ in ()).throw(RuntimeError('no llama')))
    with pytest.raises(LLMCorrectionUnavailable):
        correct_with_llm('เส็ดหรือยัง')
