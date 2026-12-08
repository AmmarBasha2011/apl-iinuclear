"""مولّد تلقائياً — مكتبة iinuclear لـ APL.

مكتبة iinuclear للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iinuclear، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IINUCLEAR_FUNCS = {
    "ينوكلير_بلوتس_بلوت_بفالوي_كورف": "iinuclear.plots.plot_pvalue_curve",
    "ينوكلير_بلوتس_بلوت_ديتيكتيونس": "iinuclear.plots.plot_detections",
    "ينوكلير_بلوتس_بلوت_كل": "iinuclear.plots.plot_all",
    "ينوكلير_بلوتس_بلوت_هيستوجرام": "iinuclear.plots.plot_histogram",
    "ينوكلير_بلوتس_بلوت_يماج": "iinuclear.plots.plot_image",
    "ينوكلير_وتيلس_تشيك_نوكلير": "iinuclear.utils.check_nuclear",
    "ينوكلير_وتيلس_جلب_بس_1_يماج": "iinuclear.utils.get_ps1_image",
    "ينوكلير_وتيلس_جلب_بيانات": "iinuclear.utils.get_data",
    "ينوكلير_وتيلس_جلب_تنس_كريدينتيالس": "iinuclear.utils.get_tns_credentials",
    "ينوكلير_وتيلس_جلب_تنس_كوردس": "iinuclear.utils.get_tns_coords",
    "ينوكلير_وتيلس_جلب_جالاكسي_سينتير": "iinuclear.utils.get_galaxy_center",
    "ينوكلير_وتيلس_جلب_زتف_اسم": "iinuclear.utils.get_ztf_name",
    "ينوكلير_وتيلس_جلب_زتف_كورديناتيس": "iinuclear.utils.get_ztf_coordinates",
    "ينوكلير_وتيلس_جلب_سدس_يماج": "iinuclear.utils.get_sdss_image",
    "ينوكلير_وتيلس_جلب_كلوسيست_طابق": "iinuclear.utils.get_closest_match",
    "ينوكلير_وتيلس_جلب_كورديناتيس": "iinuclear.utils.get_coordinates",
    "ينوكلير_وتيلس_ريك_سيباراتيون": "iinuclear.utils.rice_separation",
    "ينوكلير_وتيلس_كالك_استروميتريك_خطأ": "iinuclear.utils.calc_astrometric_error",
    "ينوكلير_وتيلس_كالك_سيباراتيونس": "iinuclear.utils.calc_separations",
    "ينوكلير_وتيلس_كويري_بانستارس": "iinuclear.utils.query_panstarrs",
    "ينوكلير_وتيلس_كويري_زتف_ساورسيس": "iinuclear.utils.query_ztf_sources",
    "ينوكلير_وتيلس_كويري_سدس": "iinuclear.utils.query_sdss",
}

IINUCLEAR_CONSTS = {
}

IMPORT_MODULES = ['iinuclear', 'iinuclear.isit', 'iinuclear.plots', 'iinuclear.utils']
IMPORT_CHECK = r"(?<![\w.])(?:iinuclear)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IINUCLEAR_HELP = [
    "# iinuclear - مكتبة iinuclear للغة APL",
]

_IINUCLEAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iinuclear_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IINUCLEAR_CONSTS:
        return IINUCLEAR_CONSTS[word]
    if word in IINUCLEAR_FUNCS:
        return IINUCLEAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IINUCLEAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IINUCLEAR_TOKEN.sub(_iinuclear_replace, text)
