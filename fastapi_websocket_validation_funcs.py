"""مولّد تلقائياً — مكتبة fastapi_websocket_validation لـ APL.

مكتبة fastapi_websocket_validation للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_websocket_validation، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_WEBSOCKET_VALIDATION_FUNCS = {
    "فاستابي_ويبسوكيت_فاليداتيون_هاندلير_ويب_سوكيت_ميساج": "fastapi_websocket_validation.handler.WebSocketMessage",
    "فاستابي_ويبسوكيت_فاليداتيون_هاندلير_ويب_سوكيت_هاندلير": "fastapi_websocket_validation.handler.WebSocketHandler",
    "فاستابي_ويبسوكيت_فاليداتيون_هاندلير_ويب_سوكيت_هاندلير_جلب_ستشيما": "fastapi_websocket_validation.handler.WebSocketHandler.get_schema",
    "فاستابي_ويبسوكيت_فاليداتيون_هاندلير_ويب_سوكيت_هاندلير_ديسباتش": "fastapi_websocket_validation.handler.WebSocketHandler.dispatch",
    "فاستابي_ويبسوكيت_فاليداتيون_هاندلير_ويب_سوكيت_هاندلير_ريجيستير_اوتجوينج_ميساج_ستشيما": "fastapi_websocket_validation.handler.WebSocketHandler.register_outgoing_message_schema",
    "فاستابي_ويبسوكيت_فاليداتيون_هاندلير_ويب_سوكيت_هاندلير_ريجيستير_هاندلير": "fastapi_websocket_validation.handler.WebSocketHandler.register_handler",
}

FASTAPI_WEBSOCKET_VALIDATION_CONSTS = {
}

IMPORT_MODULES = ['fastapi_websocket_validation', 'fastapi_websocket_validation.handler']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_websocket_validation)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_WEBSOCKET_VALIDATION_HELP = [
    "# fastapi_websocket_validation - مكتبة fastapi_websocket_validation للغة APL",
]

_FASTAPI_WEBSOCKET_VALIDATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_websocket_validation_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_WEBSOCKET_VALIDATION_CONSTS:
        return FASTAPI_WEBSOCKET_VALIDATION_CONSTS[word]
    if word in FASTAPI_WEBSOCKET_VALIDATION_FUNCS:
        return FASTAPI_WEBSOCKET_VALIDATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_WEBSOCKET_VALIDATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_WEBSOCKET_VALIDATION_TOKEN.sub(_fastapi_websocket_validation_replace, text)
