"""مولّد تلقائياً — مكتبة times لـ APL.

مكتبة times للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية times، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIMES_FUNCS = {
    "تيميس_إلى_لوكال": "times.to_local",
    "تيميس_إلى_ونيفيرسال": "times.to_universal",
    "تيميس_إلى_ونيكس": "times.to_unix",
    "تيميس_فروم_لوكال": "times.from_local",
    "تيميس_فروم_ونيكس": "times.from_unix",
    "تيميس_فورمات": "times.format",
}

TIMES_CONSTS = {
    "تيميس_PY3": "times.PY3",
    "تيميس_فيرسيون": "times.VERSION",
    "تيميس_فيرسيون_فيرسيون": "times.version.VERSION",
}

IMPORT_MODULES = ['times', 'times.version']
IMPORT_CHECK = r"(?<![\w.])(?:times)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIMES_HELP = [
    "# times - مكتبة times للغة APL",
]

_TIMES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _times_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIMES_CONSTS:
        return TIMES_CONSTS[word]
    if word in TIMES_FUNCS:
        return TIMES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIMES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIMES_TOKEN.sub(_times_replace, text)
