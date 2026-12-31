import json
import os
import re

import pytest

from terai_router import INTENTS, IntentModel, features, route

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture(scope='module')
def model():
    return IntentModel.load()


def test_classes_match_intents(model):
    assert sorted(model.classes) == sorted(INTENTS)


def test_features_are_deterministic():
    assert features('ทำต่อ') == features('ทำต่อ')
    assert len(set(features('ทำต่อ'))) == len(features('ทำต่อ'))


@pytest.mark.parametrize('text,intent', [
    ('สวัสดีครับ', 'greet'),
    ('12 คูณ 8 ได้เท่าไร', 'calc'),
    ('ผมชื่ออะไร', 'get_name'),
    ('ผมชื่อเจมส์', 'set_name'),
    ('ทำต่อเลย', 'go_on'),
    ('ไม่เอา', 'refuse'),
    ('ขอบคุณมาก', 'thanks'),
    ('กี่โมงแล้ว', 'time'),
])
def test_obvious_sentences(text, intent):
    assert route(text)['intent'] == intent


def test_output_shape():
    r = route('เส็ดหรือยัง')
    assert set(r) == {'intent', 'confidence', 'coverage', 'normalized', 'ranking'}
    assert 0.0 <= r['confidence'] <= 1.0
    assert abs(sum(p for _, p in route('x', top=15)['ranking']) - 1.0) < 1e-9


def test_model_is_small():
    p = os.path.join(REPO, 'src', 'terai_router', 'data', 'model.json')
    assert os.path.getsize(p) < 8 * 1024 * 1024


def test_browser_demo_uses_packaged_model():
    model_path = os.path.join(REPO, 'src', 'terai_router', 'data', 'model.json')
    html_path = os.path.join(REPO, 'docs', 'index.html')
    model = json.load(open(model_path, encoding='utf-8'))
    html = open(html_path, encoding='utf-8').read()
    embedded = re.search(r'^const MODEL = (\{.*\});$', html, re.MULTILINE)
    assert embedded
    assert json.loads(embedded.group(1)) == model
    assert f"router (v{model['meta']['version']}," in html
    assert 'href="https://github.com/klanarongz2009-sketch/ter-ai/releases.atom"' in html
    assert 'href="https://klanarongz2009-sketch.github.io/ter-ai/feed.xml"' in html


def _acc(model, name):
    sets = json.load(open(os.path.join(REPO, 'eval', name), encoding='utf-8'))
    items = [it for k, v in sets.items() if not k.startswith('_') for it in v]
    return sum(model.predict(t)['intent'] == y for t, y in items) / len(items)


def test_regression_frozen_test_set(model):
    # v0.6.1 scored 0.653 on this set; v0.7 must not fall back below 0.85
    assert _acc(model, 'test_set.json') >= 0.85


def test_regression_heldout(model):
    assert _acc(model, 'heldout_v07.json') >= 0.85


def test_english_v08_regression(model):
    sets = json.load(open(os.path.join(REPO, 'eval', 'intent_en_v08.json'), encoding='utf-8'))
    items = [item for values in sets.values() for item in values]
    assert sum(model.predict(text)['intent'] == intent for text, intent in items) / len(items) >= 0.9


def test_english_v09_balanced_regression(model):
    sets = json.load(open(os.path.join(REPO, 'eval', 'intent_en_v09.json'), encoding='utf-8'))
    assert set(sets) == set(model.classes)
    for intent, items in sets.items():
        assert len(items) == 10
        correct = sum(model.predict(text)['intent'] == label for text, label in items)
        assert correct >= 9, f'{intent}: {correct}/10'


@pytest.mark.parametrize('text,intent', [
    ('what is my name', 'get_name'),
    ('do you know my name', 'get_name'),
    ('pick a number', 'random'),
])
def test_previous_english_misses(model, text, intent):
    assert model.predict(text)['intent'] == intent
