"""مولّد تلقائياً — مكتبة lsst_sphgeom لـ APL.

مكتبة lsst للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lsst، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LSST_SPHGEOM_FUNCS = {
    "لست_سفجيوم_بيكسيليزاتيون_ابك_بيكسيليزاتيون_ABC": "lsst.sphgeom.pixelization_abc.PixelizationABC",
    "لست_سفجيوم_بيكسيليزاتيون_ابك_بيكسيليزاتيون_ABC_إلى_نص": "lsst.sphgeom.pixelization_abc.PixelizationABC.toString",
    "لست_سفجيوم_بيكسيليزاتيون_ابك_بيكسيليزاتيون_ABC_بيكسيل": "lsst.sphgeom.pixelization_abc.PixelizationABC.pixel",
    "لست_سفجيوم_بيكسيليزاتيون_ابك_بيكسيليزاتيون_ABC_فهرس": "lsst.sphgeom.pixelization_abc.PixelizationABC.index",
    "لست_سفجيوم_بيكسيليزاتيون_ابك_بيكسيليزاتيون_ABC_ونيفيرس": "lsst.sphgeom.pixelization_abc.PixelizationABC.universe",
    "لست_سفجيوم_بيكسيليزاتيون_ابك_بيكسيليزاتيون_ABC_ينتيريور": "lsst.sphgeom.pixelization_abc.PixelizationABC.interior",
    "لست_سفجيوم_بيكسيليزاتيون_ابك_بيكسيليزاتيون_ABC_ينفيلوب": "lsst.sphgeom.pixelization_abc.PixelizationABC.envelope",
}

LSST_SPHGEOM_CONSTS = {
    "لست_سفجيوم_ديسجوينت": "lsst.sphgeom.DISJOINT",
    "لست_سفجيوم_ويثين": "lsst.sphgeom.WITHIN",
    "لست_سفجيوم_يحتوي": "lsst.sphgeom.CONTAINS",
    "لست_سفجيوم_ينتيرسيكتس": "lsst.sphgeom.INTERSECTS",
}

IMPORT_MODULES = ['lsst', 'lsst.sphgeom', 'lsst.sphgeom.pixelization_abc']
IMPORT_CHECK = r"(?<![\w.])(?:lsst)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LSST_SPHGEOM_HELP = [
    "# lsst_sphgeom - مكتبة lsst للغة APL",
]

_LSST_SPHGEOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lsst_sphgeom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LSST_SPHGEOM_CONSTS:
        return LSST_SPHGEOM_CONSTS[word]
    if word in LSST_SPHGEOM_FUNCS:
        return LSST_SPHGEOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LSST_SPHGEOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LSST_SPHGEOM_TOKEN.sub(_lsst_sphgeom_replace, text)
