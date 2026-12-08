"""مولّد تلقائياً — مكتبة nexov لـ APL.

مكتبة NeXov للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية NeXov، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEXOV_FUNCS = {
    "ني_كسوف_توكينيزير_حرف_قسّم": "NeXov.tokenizer.char_split",
    "ني_كسوف_توكينيزير_ميكاب_قسّم": "NeXov.tokenizer.mecab_split",
    "ني_كسوف_كلي_شغّل_توكينيز": "NeXov.cli.run_tokenize",
    "ني_كسوف_كلي_شغّل_جينيرات": "NeXov.cli.run_generate",
    "ني_كسوف_كلي_شغّل_فيسواليز": "NeXov.cli.run_visualize",
    "ني_كسوف_كلي_مين": "NeXov.cli.main",
    "ني_كسوف_كور_ماركوف_موديل": "NeXov.core.MarkovModel",
    "ني_كسوف_كور_ماركوف_موديل_بويلد": "NeXov.core.MarkovModel.build",
    "ني_كسوف_كور_ماركوف_موديل_جينيرات": "NeXov.core.MarkovModel.generate",
    "ني_كسوف_كور_ماركوف_موديل_حمّل_بيكل": "NeXov.core.MarkovModel.load_pickle",
    "ني_كسوف_كور_ماركوف_موديل_حمّل_جسون": "NeXov.core.MarkovModel.load_json",
    "ني_كسوف_كور_ماركوف_موديل_ساف_بيكل": "NeXov.core.MarkovModel.save_pickle",
    "ني_كسوف_كور_ماركوف_موديل_ساف_جسون": "NeXov.core.MarkovModel.save_json",
    "ني_كسوف_كور_ماركوف_موديل_فيسواليز": "NeXov.core.MarkovModel.visualize",
}

NEXOV_CONSTS = {
}

IMPORT_MODULES = ['NeXov', 'NeXov.cli', 'NeXov.core', 'NeXov.tokenizer']
IMPORT_CHECK = r"(?<![\w.])(?:NeXov)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEXOV_HELP = [
    "# nexov - مكتبة NeXov للغة APL",
]

_NEXOV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nexov_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEXOV_CONSTS:
        return NEXOV_CONSTS[word]
    if word in NEXOV_FUNCS:
        return NEXOV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEXOV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEXOV_TOKEN.sub(_nexov_replace, text)
