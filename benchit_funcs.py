"""مولّد تلقائياً — مكتبة benchit لـ APL.

مكتبة benchit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية benchit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BENCHIT_FUNCS = {
    "مكتبة_بريتيتابل_بريتي_تابل": "benchit.prettytable.PrettyTable",
    "مكتبة_بريتيتابل_بريتي_تابل_أضف_رو": "benchit.prettytable.PrettyTable.add_row",
    "مكتبة_بريتيتابل_بريتي_تابل_أضف_كولومن": "benchit.prettytable.PrettyTable.add_column",
    "مكتبة_بريتيتابل_بريتي_تابل_امسح": "benchit.prettytable.PrettyTable.clear",
    "مكتبة_بريتيتابل_بريتي_تابل_امسح_روس": "benchit.prettytable.PrettyTable.clear_rows",
    "مكتبة_بريتيتابل_بريتي_تابل_انسخ": "benchit.prettytable.PrettyTable.copy",
    "مكتبة_بريتيتابل_بريتي_تابل_جلب_نص": "benchit.prettytable.PrettyTable.get_string",
    "مكتبة_بريتيتابل_بريتي_تابل_جلب_هتمل_نص": "benchit.prettytable.PrettyTable.get_html_string",
    "مكتبة_بريتيتابل_بريتي_تابل_ديل_رو": "benchit.prettytable.PrettyTable.del_row",
    "مكتبة_بريتيتابل_بريتي_تابل_ضبط_ستيل": "benchit.prettytable.PrettyTable.set_style",
    "مكتبة_بريتيتابل_تابل_هاندلير": "benchit.prettytable.TableHandler",
    "مكتبة_بريتيتابل_تابل_هاندلير_جينيرات_تابل": "benchit.prettytable.TableHandler.generate_table",
    "مكتبة_بريتيتابل_تابل_هاندلير_ماك_فيلدس_فريد": "benchit.prettytable.TableHandler.make_fields_unique",
    "مكتبة_بريتيتابل_تابل_هاندلير_هاندل_بيانات": "benchit.prettytable.TableHandler.handle_data",
    "مكتبة_بريتيتابل_تابل_هاندلير_هاندل_ستارتاج": "benchit.prettytable.TableHandler.handle_starttag",
    "مكتبة_بريتيتابل_تابل_هاندلير_هاندل_يندتاج": "benchit.prettytable.TableHandler.handle_endtag",
    "مكتبة_بريتيتابل_فروم_دب_كورسور": "benchit.prettytable.from_db_cursor",
    "مكتبة_بريتيتابل_فروم_كسف": "benchit.prettytable.from_csv",
    "مكتبة_بريتيتابل_فروم_هتمل": "benchit.prettytable.from_html",
    "مكتبة_بريتيتابل_فروم_هتمل_واحد": "benchit.prettytable.from_html_one",
    "مكتبة_بريتيتابل_مين": "benchit.prettytable.main",
    "مكتبة_بينتشيت_بينتش_يت": "benchit.benchit.BenchIt",
    "مكتبة_بينتشيت_بينتش_يت_إيقاف": "benchit.benchit.BenchIt.stop",
    "مكتبة_بينتشيت_بينتش_يت_ديسبلي": "benchit.benchit.BenchIt.display",
    "مكتبة_بينتشيت_بينتش_يت_مارك": "benchit.benchit.BenchIt.mark",
    "مكتبة_بينتشيت_سينجليتون": "benchit.benchit.Singleton",
}

BENCHIT_CONSTS = {
    "مكتبة_بريتيتابل_ALL": "benchit.prettytable.ALL",
    "مكتبة_بريتيتابل_FRAME": "benchit.prettytable.FRAME",
    "مكتبة_بريتيتابل_NONE": "benchit.prettytable.NONE",
    "مكتبة_بريتيتابل_PLAIN_كولومنس": "benchit.prettytable.PLAIN_COLUMNS",
    "مكتبة_بريتيتابل_افتراضي": "benchit.prettytable.DEFAULT",
    "مكتبة_بريتيتابل_عشوائي": "benchit.prettytable.RANDOM",
    "مكتبة_بريتيتابل_مسورد_فريندلي": "benchit.prettytable.MSWORD_FRIENDLY",
    "مكتبة_بريتيتابل_هيدير": "benchit.prettytable.HEADER",
}

IMPORT_MODULES = ['benchit', 'benchit.benchit', 'benchit.prettytable']
IMPORT_CHECK = r"(?<![\w.])(?:benchit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BENCHIT_HELP = [
    "# benchit - مكتبة benchit للغة APL",
]

_BENCHIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _benchit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BENCHIT_CONSTS:
        return BENCHIT_CONSTS[word]
    if word in BENCHIT_FUNCS:
        return BENCHIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BENCHIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BENCHIT_TOKEN.sub(_benchit_replace, text)
