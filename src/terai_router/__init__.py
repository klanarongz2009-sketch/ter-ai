"""TER-AI: offline Thai intent router. Typo correction is LLM-only now
(see terai_router.intent_llm); the former rule table has been removed.

    >>> from terai_router import route
    >>> route('เส็ดหรือยัง')['intent']
    'status'
"""
from .model import IntentModel, features
from .normalizer import normalize, skeleton
from .intent_llm import LLMCorrectionUnavailable, correct_with_llm, route_with_llm

__version__ = '0.19.0'
__all__ = ['IntentModel', 'route', 'route_with_llm', 'correct_with_llm', 'LLMCorrectionUnavailable',
         'normalize', 'skeleton', 'features', 'INTENTS', 'Chat', 'Knowledge', '__version__']

INTENTS = {
    'greet': 'greeting / ทักทาย',
    'help': 'ask for commands or how to use / ถามวิธีใช้',
    'time': 'ask the time or date / ถามเวลา วันที่',
    'get_name': "ask the user's own name / ถามชื่อตัวเอง",
    'set_name': 'tell or change the user name / บอกชื่อให้จำ',
    'calc': 'arithmetic / คิดเลข',
    'random': 'random number, dice, coin / สุ่ม',
    'stats': 'chat usage statistics / สถิติการคุย',
    'forget': 'clear memory / ล้างความจำ',
    'who': 'ask about the bot / ถามว่าบอทเป็นใคร',
    'thanks': 'thanks or praise / ขอบคุณ',
    'fix': 'something is wrong, redo / ผิด ให้แก้',
    'go_on': 'proceed, continue / ทำต่อ',
    'refuse': 'no, stop, cancel / ไม่เอา หยุด',
    'status': 'progress or task status / ถามความคืบหน้า',
}

_MODEL = None


def route(text, top=3, llm=False, client=None, lm=None, model=None):
    """Classify one Thai/English command. Loads the bundled model on first call.

    With llm=True the text is first corrected by a local LLM (no fixed rule
    table); without a client/lm it uses LocalLM, which downloads on first use.
    """
    global _MODEL
    if llm:
        return route_with_llm(text, top=top, client=client, lm=lm, model=model)
    if _MODEL is None:
        _MODEL = IntentModel.load()
    return _MODEL.predict(text, top=top)


from .knowledge import Knowledge  # noqa: E402
from .chat import Chat  # noqa: E402
