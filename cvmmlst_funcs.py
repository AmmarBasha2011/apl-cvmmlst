"""مولّد تلقائياً — مكتبة cvmmlst لـ APL.

مكتبة cvmmlst للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cvmmlst، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CVMMLST_FUNCS = {
    "كفملست_كفملست_أضف_ستشيم": "cvmmlst.cvmmlst.add_scheme",
    "كفملست_كفملست_ارجس_بارس": "cvmmlst.cvmmlst.args_parse",
    "كفملست_كفملست_اقرأ": "cvmmlst.cvmmlst.read",
    "كفملست_كفملست_جلب_ريل_مسار": "cvmmlst.cvmmlst.get_rel_path",
    "كفملست_كفملست_جلب_فيرسيون": "cvmmlst.cvmmlst.get_version",
    "كفملست_كفملست_شو_دب_قائمة": "cvmmlst.cvmmlst.show_db_list",
    "كفملست_كفملست_مين": "cvmmlst.cvmmlst.main",
    "كفملست_كفملست_ينيتياليز_دب": "cvmmlst.cvmmlst.initialize_db",
    "كفملست_ملست_MLST": "cvmmlst.mlst.MLST",
    "كفملست_ملست_MLST_بروسيس_بلاست_ريسولتس": "cvmmlst.mlst.MLST.process_blast_results",
    "كفملست_ملست_MLST_بويلد_جينوتيب": "cvmmlst.mlst.MLST.build_genotype",
    "كفملست_ملست_MLST_بيوبيثون_بلاست": "cvmmlst.mlst.MLST.biopython_blast",
    "كفملست_ملست_MLST_جلب_بيست_ستشيم": "cvmmlst.mlst.MLST.get_best_scheme",
    "كفملست_ملست_MLST_جلب_ست": "cvmmlst.mlst.MLST.get_st",
}

CVMMLST_CONSTS = {
}

IMPORT_MODULES = ['cvmmlst', 'cvmmlst.cvmmlst', 'cvmmlst.mlst']
IMPORT_CHECK = r"(?<![\w.])(?:cvmmlst)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CVMMLST_HELP = [
    "# cvmmlst - مكتبة cvmmlst للغة APL",
]

_CVMMLST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cvmmlst_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CVMMLST_CONSTS:
        return CVMMLST_CONSTS[word]
    if word in CVMMLST_FUNCS:
        return CVMMLST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CVMMLST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CVMMLST_TOKEN.sub(_cvmmlst_replace, text)
