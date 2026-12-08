"""مولّد تلقائياً — مكتبة kanjize لـ APL.

مكتبة kanjize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kanjize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KANJIZE_FUNCS = {
    "كانجيز_كانجيز_بارس_شورت": "kanjize.kanjize.parse_short",
    "كانجيز_كانجيز_رقم": "kanjize.kanjize.Number",
    "كانجيز_كانجيز_رقم_2_كانجي": "kanjize.kanjize.number2kanji",
    "كانجيز_كانجيز_رقم_إلى_كانجي": "kanjize.kanjize.Number.to_kanji",
    "كانجيز_كانجيز_رقم_فروم_كانجي": "kanjize.kanjize.Number.from_kanji",
    "كانجيز_كانجيز_كانجي_2_رقم": "kanjize.kanjize.kanji2number",
    "كانجيز_كانجيز_كانجي_نوع": "kanjize.kanjize.KanjiType",
    "كانجيز_كانجيز_كانجيز_زيرو": "kanjize.kanjize.KanjizeZero",
    "كانجيز_كانجيز_كانجيز_ستيل": "kanjize.kanjize.KanjizeStyle",
    "كانجيز_كانجيز_كانجيز_كونفيجوراتيون": "kanjize.kanjize.KanjizeConfiguration",
}

KANJIZE_CONSTS = {
}

IMPORT_MODULES = ['kanjize', 'kanjize.kanjize']
IMPORT_CHECK = r"(?<![\w.])(?:kanjize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KANJIZE_HELP = [
    "# kanjize - مكتبة kanjize للغة APL",
]

_KANJIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kanjize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KANJIZE_CONSTS:
        return KANJIZE_CONSTS[word]
    if word in KANJIZE_FUNCS:
        return KANJIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KANJIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KANJIZE_TOKEN.sub(_kanjize_replace, text)
