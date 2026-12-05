"""Thai text normalization used before the intent model.

Typo correction is now entirely LLM-based (see terai_router.intent_llm);
the former rule table (data/typo_pairs.json: context regex rules + known
typo pairs) has been removed. normalize() itself no longer fixes known
typos; it only collapses a character repeated 4+ times
(อีกแล้ววววว -> อีกแล้ว). Use correct_with_llm() / route_with_llm() when
LLM typo correction is available.

skeleton() is a phonetic folding (tone and silent marks dropped, same-sound
consonants and long/short vowels merged). The model uses it as extra
features, so typos that are not corrected still land near the correct word.
"""
import re


_REPEAT = re.compile(r'(.)\1{3,}')


def normalize(text, return_changes=False):
    """Collapse repeated characters only; typo correction is LLM-only now.

    normalize('เส็ดยัง') == 'เส็ดยัง' (unchanged). For LLM correction use
    terai_router.intent_llm.correct_with_llm().
    """
    out = text
    changes = []
    new = _REPEAT.sub(r'\1', out)
    if new != out:
        changes.append('repeat-collapse')
        out = new
    return (out, changes) if return_changes else out


_DIGITS = re.compile(r'[0-9\u0E50-\u0E59]+')
_SPACE = re.compile(r'\s+')


def fold(text):
    """Lowercase, every run of digits (Arabic or Thai) -> '0', whitespace collapsed."""
    t = _DIGITS.sub('0', text.lower())
    return _SPACE.sub(' ', t).strip()


_DROP = dict.fromkeys(map(ord, '\u0E48\u0E49\u0E4A\u0E4B\u0E4C\u0E47\u0E3A\u0E4D'), None)
_FOLD = str.maketrans({
    'ภ': 'พ', 'ผ': 'พ', 'ฝ': 'ฟ', 'ฐ': 'ท', 'ถ': 'ท', 'ฑ': 'ท', 'ฒ': 'ท', 'ธ': 'ท', 'ณ': 'น', 'ญ': 'ย',
    'ข': 'ค', 'ฆ': 'ค', 'ศ': 'ส', 'ษ': 'ส', 'ซ': 'ส', 'ฎ': 'ด', 'ฏ': 'ต', 'ฬ': 'ล', 'ฮ': 'ห',
    'ใ': 'ไ', 'ฌ': 'ช', 'ฉ': 'ช',
    'ี': 'ิ', 'ู': 'ุ', 'ื': 'ึ',
})
_LEAD_H = re.compile(r'ห(?=[งญนมยรลว])')


def skeleton(text):
    """Phonetic folding: skeleton('หน่อย') == skeleton('น้อย') == 'นอย'."""
    t = text.lower().translate(_DROP).translate(_FOLD)
    t = _LEAD_H.sub('', t)
    return t.replace('ทร', 'ส')
