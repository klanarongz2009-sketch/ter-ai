"""Normalizer after the rule table was replaced by LLM correction.

normalize() no longer fixes known typos (that is intent_llm.correct_with_llm /
route_with_llm). It only collapses repeated characters. fold() and
skeleton() are unchanged.
"""
import pytest

from terai_router.normalizer import fold, normalize, skeleton


def test_normalize_no_longer_fixes_known_typos():
    # Rule table removed: LLM correction is the only typo fixer now.
    assert normalize('เส็ดหรือยัง') == 'เส็ดหรือยัง'


def test_guard_keeps_correct_word():
    # Nothing is rewritten, so correct words are trivially kept.
    assert normalize('พิมพ์ผิด') == 'พิมพ์ผิด'


def test_repeat_collapse():
    assert normalize('ไม่ต้องแล้ววววว').endswith('แล้ว')


def test_return_changes_repeat_only():
    out, ch = normalize('เส็ดยัง', return_changes=True)
    assert out == 'เส็ดยัง' and ch == []
    out, ch = normalize('ไม่ต้องแล้ววววว', return_changes=True)
    assert ch == ['repeat-collapse']


def test_fold_digits_and_space():
    assert fold('  12  คูณ ๑๒ ') == '0 คูณ 0'
    assert fold('ABC') == 'abc'


def test_skeleton_merges_same_sound():
    assert skeleton('หน่อย') == skeleton('น้อย')
    assert skeleton('ได้') == skeleton('ใด้')
