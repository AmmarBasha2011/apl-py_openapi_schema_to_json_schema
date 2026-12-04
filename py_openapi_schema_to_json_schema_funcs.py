"""مولّد تلقائياً — مكتبة py_openapi_schema_to_json_schema لـ APL.

مكتبة openapi_schema_to_json_schema للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openapi_schema_to_json_schema، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_FUNCS = {
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_باتيرن_بروبيرتيس_هاندلير": "openapi_schema_to_json_schema.to_jsonschema.patternPropertiesHandler",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_ريسولف_نوت_سوبورتيد": "openapi_schema_to_json_schema.to_jsonschema.resolveNotSupported",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_فاليدات_نوع": "openapi_schema_to_json_schema.to_jsonschema.validateType",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_كلين_ريكويريد": "openapi_schema_to_json_schema.to_jsonschema.cleanRequired",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_كونفيرت": "openapi_schema_to_json_schema.to_jsonschema.convert",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_كونفيرت_أنواع": "openapi_schema_to_json_schema.to_jsonschema.convertTypes",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_كونفيرت_باتيرن_بروبيرتيس": "openapi_schema_to_json_schema.to_jsonschema.convertPatternProperties",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_كونفيرت_بروبيرتيس": "openapi_schema_to_json_schema.to_jsonschema.convertProperties",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_كونفيرت_دوك": "openapi_schema_to_json_schema.to_jsonschema.convertDoc",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_كونفيرت_ستشيما": "openapi_schema_to_json_schema.to_jsonschema.convertSchema",
    "وبينابي_ستشيما_إلى_جسون_ستشيما_إلى_جسونستشيما_ينفاليد_نوع_خطأ": "openapi_schema_to_json_schema.to_jsonschema.InvalidTypeError",
}

PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_CONSTS = {
}

IMPORT_MODULES = ['openapi_schema_to_json_schema', 'openapi_schema_to_json_schema.to_jsonschema']
IMPORT_CHECK = r"(?<![\w.])(?:openapi_schema_to_json_schema)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_HELP = [
    "# py_openapi_schema_to_json_schema - مكتبة openapi_schema_to_json_schema للغة APL",
]

_PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_openapi_schema_to_json_schema_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_CONSTS:
        return PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_CONSTS[word]
    if word in PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_FUNCS:
        return PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_OPENAPI_SCHEMA_TO_JSON_SCHEMA_TOKEN.sub(_py_openapi_schema_to_json_schema_replace, text)
