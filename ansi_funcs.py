"""مولّد تلقائياً — مكتبة ansi لـ APL.

مكتبة ansi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSI_FUNCS = {
    "انسي_تسلسل_OSC_جينيراتور": "ansi.sequence.OSCGenerator",
    "انسي_تسلسل_تسلسل": "ansi.sequence.sequence",
    "انسي_تسلسل_تسلسل_جينيراتور": "ansi.sequence.SequenceGenerator",
    "انسي_تسلسل_وسك": "ansi.sequence.osc",
    "انسي_كولاور_أساس_جرافيك": "ansi.colour.base.Graphic",
    "انسي_كولاور_رجب_رجب_16": "ansi.colour.rgb.rgb16",
    "انسي_كولاور_رجب_رجب_256": "ansi.colour.rgb.rgb256",
    "انسي_كولاور_رجب_رجب_8": "ansi.colour.rgb.rgb8",
    "انسي_كولاور_رجب_رجب_ديستانك": "ansi.colour.rgb.rgb_distance",
    "انسي_كولاور_رجب_رجب_ريدوك": "ansi.colour.rgb.rgb_reduce",
    "انسي_يتيرم_اتينتيون": "ansi.iterm.attention",
    "انسي_يتيرم_بادج": "ansi.iterm.badge",
    "انسي_يتيرم_كورسور": "ansi.iterm.cursor",
    "انسي_يتيرم_كورسورجويد": "ansi.iterm.cursorguide",
    "انسي_يتيرم_يماج": "ansi.iterm.image",
}

ANSI_CONSTS = {
    "انسي_تسلسل_BEL": "ansi.sequence.BEL",
    "انسي_تسلسل_CSI": "ansi.sequence.CSI",
    "انسي_تسلسل_OSC": "ansi.sequence.OSC",
    "انسي_تسلسل_TYPE_تشيكينج": "ansi.sequence.TYPE_CHECKING",
}

IMPORT_MODULES = ['ansi', 'ansi.colour.base', 'ansi.colour.rgb', 'ansi.iterm', 'ansi.sequence']
IMPORT_CHECK = r"(?<![\w.])(?:ansi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSI_HELP = [
    "# ansi - مكتبة ansi للغة APL",
]

_ANSI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSI_CONSTS:
        return ANSI_CONSTS[word]
    if word in ANSI_FUNCS:
        return ANSI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSI_TOKEN.sub(_ansi_replace, text)
