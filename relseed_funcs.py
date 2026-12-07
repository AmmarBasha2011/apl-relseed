"""مولّد تلقائياً — مكتبة relseed لـ APL.

مكتبة relseed للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية relseed، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RELSEED_FUNCS = {
    "ريلسيد_أنواع_جين_آخر_اسم": "relseed.types.gen_last_name",
    "ريلسيد_أنواع_جين_أول_اسم": "relseed.types.gen_first_name",
    "ريلسيد_أنواع_جين_ادريس": "relseed.types.gen_address",
    "ريلسيد_أنواع_جين_اسم": "relseed.types.gen_name",
    "ريلسيد_أنواع_جين_اضمم": "relseed.types.gen_zip",
    "ريلسيد_أنواع_جين_تاريخ": "relseed.types.gen_date",
    "ريلسيد_أنواع_جين_تاريخ_ووقت": "relseed.types.gen_datetime",
    "ريلسيد_أنواع_جين_حالة": "relseed.types.gen_state",
    "ريلسيد_أنواع_جين_حالة_ابر": "relseed.types.gen_state_abbr",
    "ريلسيد_أنواع_جين_ديسيمال": "relseed.types.gen_decimal",
    "ريلسيد_أنواع_جين_ستريت": "relseed.types.gen_street",
    "ريلسيد_أنواع_جين_سيتي": "relseed.types.gen_city",
    "ريلسيد_أنواع_جين_صحيح": "relseed.types.gen_int",
    "ريلسيد_أنواع_جين_عشري": "relseed.types.gen_float",
    "ريلسيد_أنواع_جين_فك": "relseed.types.gen_fk",
    "ريلسيد_أنواع_جين_فون": "relseed.types.gen_phone",
    "ريلسيد_أنواع_جين_كاونتري": "relseed.types.gen_country",
    "ريلسيد_أنواع_جين_كومباني": "relseed.types.gen_company",
    "ريلسيد_أنواع_جين_كونست": "relseed.types.gen_const",
    "ريلسيد_أنواع_جين_منطقي": "relseed.types.gen_bool",
    "ريلسيد_أنواع_جين_نص": "relseed.types.gen_string",
    "ريلسيد_أنواع_جين_نص_2": "relseed.types.gen_text",
    "ريلسيد_أنواع_جين_ورل": "relseed.types.gen_url",
    "ريلسيد_أنواع_جين_ويد": "relseed.types.gen_uuid",
    "ريلسيد_أنواع_جين_يبف_4": "relseed.types.gen_ipv4",
    "ريلسيد_أنواع_جين_يد": "relseed.types.gen_id",
    "ريلسيد_أنواع_جين_يميل": "relseed.types.gen_email",
    "ريلسيد_أنواع_جين_ينوم": "relseed.types.gen_enum",
    "ريلسيد_أنواع_جينيرات_قيمة": "relseed.types.generate_value",
    "ريلسيد_أنواع_دراو_كونتيكست": "relseed.types.DrawContext",
    "ريلسيد_بروفيل_اكتب_بروفيل": "relseed.profile.write_profile",
    "ريلسيد_بروفيل_بروفيل_كسف": "relseed.profile.profile_csv",
    "ريلسيد_بروفيل_بروفيل_مسار": "relseed.profile.profile_path",
    "ريلسيد_بروفيل_كولومن_إحصاءات": "relseed.profile.ColumnStats",
    "ريلسيد_تشيك_حمّل_روس": "relseed.check.load_rows",
    "ريلسيد_تشيك_فيندينج": "relseed.check.Finding",
    "ريلسيد_تشيك_ليك_تشيك": "relseed.check.leak_check",
    "ريلسيد_تشيك_ليك_ريبورت": "relseed.check.LeakReport",
    "ريلسيد_تشيك_ليك_ريبورت_إلى_قاموس": "relseed.check.LeakReport.to_dict",
    "ريلسيد_تشيك_ليك_ريبورت_فورمات_نص": "relseed.check.LeakReport.format_text",
    "ريلسيد_ستشيما_بارس_ستشيما": "relseed.schema.parse_schema",
    "ريلسيد_ستشيما_بارس_نولابل": "relseed.schema.parse_nullable",
    "ريلسيد_ستشيما_تابل": "relseed.schema.Table",
    "ريلسيد_ستشيما_تابل_إلى_قاموس": "relseed.schema.Table.to_dict",
    "ريلسيد_ستشيما_تابل_فيلد_طبّق": "relseed.schema.Table.field_map",
    "ريلسيد_ستشيما_تكرار_تابل_ناميس": "relseed.schema.iter_table_names",
    "ريلسيد_ستشيما_توبولوجيكال_تابليس": "relseed.schema.topological_tables",
    "ريلسيد_ستشيما_حمّل_ستشيما": "relseed.schema.load_schema",
    "ريلسيد_ستشيما_ستشيما": "relseed.schema.Schema",
    "ريلسيد_ستشيما_ستشيما_إلى_قاموس": "relseed.schema.Schema.to_dict",
    "ريلسيد_ستشيما_ستشيما_تابل_طبّق": "relseed.schema.Schema.table_map",
    "ريلسيد_ستشيما_فرّغ_ستشيما": "relseed.schema.dump_schema",
    "ريلسيد_ستشيما_فيلد": "relseed.schema.Field",
    "ريلسيد_ستشيما_فيلد_إلى_قاموس": "relseed.schema.Field.to_dict",
    "ريلسيد_ستشيما_هل_يدينت": "relseed.schema.is_ident",
    "ريلسيد_كلي_مين": "relseed.cli.main",
    "ريلسيد_وريتيرس_اكتب_باركويت": "relseed.writers.write_parquet",
    "ريلسيد_وريتيرس_اكتب_تابليس": "relseed.writers.write_tables",
    "ريلسيد_وريتيرس_اكتب_جسونل": "relseed.writers.write_jsonl",
    "ريلسيد_وريتيرس_اكتب_سقل": "relseed.writers.write_sql",
    "ريلسيد_وريتيرس_اكتب_كسف": "relseed.writers.write_csv",
    "ريلسيد_وريتيرس_كولومنس_فروم_ستشيما": "relseed.writers.columns_from_schema",
    "ريلسيد_يرورس_ريل_سيد_خطأ": "relseed.errors.RelSeedError",
}

RELSEED_CONSTS = {
    "ريلسيد_أنواع_PHONE_AREA": "relseed.types.PHONE_AREA",
    "ريلسيد_أنواع_ROUND_HALF_EVEN": "relseed.types.ROUND_HALF_EVEN",
    "ريلسيد_ستشيما_MAX_ROWS": "relseed.schema.MAX_ROWS",
    "ريلسيد_كلي_EXIT_FAIL": "relseed.cli.EXIT_FAIL",
    "ريلسيد_كلي_EXIT_OK": "relseed.cli.EXIT_OK",
}

IMPORT_MODULES = ['relseed', 'relseed.check', 'relseed.cli', 'relseed.errors', 'relseed.generate', 'relseed.profile', 'relseed.schema', 'relseed.types', 'relseed.writers']
IMPORT_CHECK = r"(?<![\w.])(?:relseed)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RELSEED_HELP = [
    "# relseed - مكتبة relseed للغة APL",
]

_RELSEED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _relseed_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RELSEED_CONSTS:
        return RELSEED_CONSTS[word]
    if word in RELSEED_FUNCS:
        return RELSEED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RELSEED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RELSEED_TOKEN.sub(_relseed_replace, text)
