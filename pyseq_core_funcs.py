"""مولّد تلقائياً — مكتبة pyseq_core لـ APL.

مكتبة pyseq_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyseq_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSEQ_CORE_FUNCS = {
    "بيسيق_كور_أساس_كوم_أساس_COM": "pyseq_core.base_com.BaseCOM",
    "بيسيق_كور_أساس_كوم_أساس_COM_أغلق": "pyseq_core.base_com.BaseCOM.close",
    "بيسيق_كور_أساس_كوم_أساس_COM_كوماند": "pyseq_core.base_com.BaseCOM.command",
    "بيسيق_كور_أساس_كوم_أساس_COM_كونيكت": "pyseq_core.base_com.BaseCOM.connect",
    "بيسيق_كور_أساس_كوم_سيريال_COM": "pyseq_core.base_com.SerialCOM",
    "بيسيق_كور_أساس_كوم_سيريال_COM_أغلق": "pyseq_core.base_com.SerialCOM.close",
    "بيسيق_كور_أساس_كوم_سيريال_COM_اقرأ": "pyseq_core.base_com.SerialCOM.read",
    "بيسيق_كور_أساس_كوم_سيريال_COM_اكتب": "pyseq_core.base_com.SerialCOM.write",
    "بيسيق_كور_أساس_كوم_سيريال_COM_كوماند": "pyseq_core.base_com.SerialCOM.command",
    "بيسيق_كور_أساس_كوم_سيريال_COM_كونيكت": "pyseq_core.base_com.SerialCOM.connect",
    "بيسيق_كور_ريسيرفاتيون_سيستيم_ريسيرف_ميكروسكوب": "pyseq_core.reservation_system.reserve_microscope",
    "بيسيق_كور_ريسيرفاتيون_سيستيم_ريسيرفاتيون_سيستيم": "pyseq_core.reservation_system.ReservationSystem",
}

PYSEQ_CORE_CONSTS = {
}

IMPORT_MODULES = ['pyseq_core', 'pyseq_core.base_com', 'pyseq_core.reservation_system']
IMPORT_CHECK = r"(?<![\w.])(?:pyseq_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSEQ_CORE_HELP = [
    "# pyseq_core - مكتبة pyseq_core للغة APL",
]

_PYSEQ_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyseq_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSEQ_CORE_CONSTS:
        return PYSEQ_CORE_CONSTS[word]
    if word in PYSEQ_CORE_FUNCS:
        return PYSEQ_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSEQ_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSEQ_CORE_TOKEN.sub(_pyseq_core_replace, text)
