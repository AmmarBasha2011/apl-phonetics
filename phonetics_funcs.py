"""مولّد تلقائياً — مكتبة phonetics لـ APL.

مكتبة phonetics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية phonetics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHONETICS_FUNCS = {
    "فونيتيكس_وتيلس_ستارتسويث": "phonetics.utils.startswith",
    "فونيتيكس_وتيلس_كسول_نص": "phonetics.utils.LazyString",
    "فونيتيكس_وتيلس_كسول_نص_جلب": "phonetics.utils.LazyString.get",
    "فونيتيكس_وتيلس_يسفويل": "phonetics.utils.isvowel",
    "فونيتيكس_وتيلس_يسلافوجيرمانيك": "phonetics.utils.isslavogermanic",
    "فونيتيكس_وتيلس_يندسويث": "phonetics.utils.endswith",
}

PHONETICS_CONSTS = {
}

IMPORT_MODULES = ['phonetics', 'phonetics.metaphone', 'phonetics.nysiis', 'phonetics.soundex', 'phonetics.utils']
IMPORT_CHECK = r"(?<![\w.])(?:phonetics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHONETICS_HELP = [
    "# phonetics - مكتبة phonetics للغة APL",
]

_PHONETICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _phonetics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHONETICS_CONSTS:
        return PHONETICS_CONSTS[word]
    if word in PHONETICS_FUNCS:
        return PHONETICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHONETICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHONETICS_TOKEN.sub(_phonetics_replace, text)
