"""مولّد تلقائياً — مكتبة jsonc_parser لـ APL.

مكتبة jsonc_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonc_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONC_PARSER_FUNCS = {
    "جسونك_بارسير_بارسير_جسونك_بارسير": "jsonc_parser.parser.JsoncParser",
    "جسونك_بارسير_بارسير_جسونك_بارسير_بارس_ملف": "jsonc_parser.parser.JsoncParser.parse_file",
    "جسونك_بارسير_بارسير_جسونك_بارسير_بارس_نص": "jsonc_parser.parser.JsoncParser.parse_str",
    "جسونك_بارسير_بارسير_جسونك_بارسير_كونفيرت_إلى_جسون": "jsonc_parser.parser.JsoncParser.convert_to_json",
    "جسونك_بارسير_بارسير_جسونك_بارسير_كونفيرت_إلى_جسونك": "jsonc_parser.parser.JsoncParser.convert_to_jsonc",
    "جسونك_بارسير_يرورس_بارسير_خطأ": "jsonc_parser.errors.ParserError",
    "جسونك_بارسير_يرورس_فونكتيون_باراميتير_خطأ": "jsonc_parser.errors.FunctionParameterError",
    "جسونك_بارسير_يرورس_ملف_خطأ": "jsonc_parser.errors.FileError",
}

JSONC_PARSER_CONSTS = {
}

IMPORT_MODULES = ['jsonc_parser', 'jsonc_parser.errors', 'jsonc_parser.parser']
IMPORT_CHECK = r"(?<![\w.])(?:jsonc_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONC_PARSER_HELP = [
    "# jsonc_parser - مكتبة jsonc_parser للغة APL",
]

_JSONC_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonc_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONC_PARSER_CONSTS:
        return JSONC_PARSER_CONSTS[word]
    if word in JSONC_PARSER_FUNCS:
        return JSONC_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONC_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONC_PARSER_TOKEN.sub(_jsonc_parser_replace, text)
