"""مولّد تلقائياً — مكتبة markupever لـ APL.

مكتبة markupever للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية markupever، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARKUPEVER_FUNCS = {
    "ماركوبيفير_بارسير_بارس": "markupever.parser.parse",
    "ماركوبيفير_بارسير_بارس_ملف": "markupever.parser.parse_file",
    "ماركوبيفير_بارسير_بارسير": "markupever.parser.Parser",
    "ماركوبيفير_بارسير_بارسير_اكتب": "markupever.parser.Parser.write",
    "ماركوبيفير_بارسير_بارسير_بروسيس": "markupever.parser.Parser.process",
    "ماركوبيفير_بارسير_بارسير_فينيش": "markupever.parser.Parser.finish",
    "ماركوبيفير_بارسير_بارسير_وريتابل": "markupever.parser.Parser.writable",
    "ماركوبيفير_بارسير_بارسير_يرورس": "markupever.parser.Parser.errors",
    "ماركوبيفير_بارسير_بارسير_ينتو_دوم": "markupever.parser.Parser.into_dom",
    "ماركوبيفير_دوم_أساس_نود": "markupever.dom.BaseNode",
    "ماركوبيفير_دوم_أساس_نود_آخر_تشيلدرين": "markupever.dom.BaseNode.last_children",
    "ماركوبيفير_دوم_أساس_نود_أول_تشيلدرين": "markupever.dom.BaseNode.first_children",
    "ماركوبيفير_دوم_أساس_نود_اتاتش": "markupever.dom.BaseNode.attach",
    "ماركوبيفير_دوم_أساس_نود_التالي_سيبلينجس": "markupever.dom.BaseNode.next_siblings",
    "ماركوبيفير_دوم_أساس_نود_انسيستورس": "markupever.dom.BaseNode.ancestors",
    "ماركوبيفير_دوم_أساس_نود_بريف_سيبلينجس": "markupever.dom.BaseNode.prev_siblings",
    "ماركوبيفير_دوم_أساس_نود_ترافيرس": "markupever.dom.BaseNode.traverse",
    "ماركوبيفير_دوم_أساس_نود_تري": "markupever.dom.BaseNode.tree",
    "ماركوبيفير_دوم_أساس_نود_تشيلدرين": "markupever.dom.BaseNode.children",
    "ماركوبيفير_دوم_أساس_نود_ديتاتش": "markupever.dom.BaseNode.detach",
    "ماركوبيفير_دوم_أساس_نود_ديسيندانتس": "markupever.dom.BaseNode.descendants",
    "ماركوبيفير_دوم_أساس_نود_سترينجس": "markupever.dom.BaseNode.strings",
    "ماركوبيفير_دوم_أساس_نود_سيرياليز": "markupever.dom.BaseNode.serialize",
    "ماركوبيفير_دوم_أساس_نود_سيرياليز_بايتات": "markupever.dom.BaseNode.serialize_bytes",
    "ماركوبيفير_دوم_أساس_نود_سيليكت": "markupever.dom.BaseNode.select",
    "ماركوبيفير_دوم_أساس_نود_سيليكت_واحد": "markupever.dom.BaseNode.select_one",
    "ماركوبيفير_دوم_أساس_نود_نص": "markupever.dom.BaseNode.text",
    "ماركوبيفير_دوم_اترس_قائمة": "markupever.dom.AttrsList",
    "ماركوبيفير_دوم_اترس_قائمة_أدرج": "markupever.dom.AttrsList.insert",
    "ماركوبيفير_دوم_اترس_قائمة_ألحق": "markupever.dom.AttrsList.append",
    "ماركوبيفير_دوم_اترس_قائمة_احذف": "markupever.dom.AttrsList.remove",
    "ماركوبيفير_دوم_اترس_قائمة_اسحب": "markupever.dom.AttrsList.pop",
    "ماركوبيفير_دوم_اترس_قائمة_اعكس": "markupever.dom.AttrsList.reverse",
    "ماركوبيفير_دوم_اترس_قائمة_امسح": "markupever.dom.AttrsList.clear",
    "ماركوبيفير_دوم_اترس_قائمة_جلب": "markupever.dom.AttrsList.get",
    "ماركوبيفير_دوم_اترس_قائمة_ديدوب": "markupever.dom.AttrsList.dedup",
    "ماركوبيفير_دوم_اترس_قائمة_عناصر": "markupever.dom.AttrsList.items",
    "ماركوبيفير_دوم_اترس_قائمة_فهرس": "markupever.dom.AttrsList.index",
    "ماركوبيفير_دوم_اترس_قائمة_قيم": "markupever.dom.AttrsList.values",
    "ماركوبيفير_دوم_اترس_قائمة_مدّد": "markupever.dom.AttrsList.extend",
    "ماركوبيفير_دوم_اترس_قائمة_مفاتيح": "markupever.dom.AttrsList.keys",
    "ماركوبيفير_دوم_بروسيسينج_ينستروكتيون": "markupever.dom.ProcessingInstruction",
    "ماركوبيفير_دوم_تري_دوم": "markupever.dom.TreeDom",
    "ماركوبيفير_دوم_تري_دوم_روت": "markupever.dom.TreeDom.root",
    "ماركوبيفير_دوم_تري_دوم_سيرياليز": "markupever.dom.TreeDom.serialize",
    "ماركوبيفير_دوم_تري_دوم_سيرياليز_بايتات": "markupever.dom.TreeDom.serialize_bytes",
    "ماركوبيفير_دوم_تري_دوم_سيليكت": "markupever.dom.TreeDom.select",
    "ماركوبيفير_دوم_تري_دوم_سيليكت_واحد": "markupever.dom.TreeDom.select_one",
    "ماركوبيفير_دوم_تري_دوم_ناميسباسيس": "markupever.dom.TreeDom.namespaces",
    "ماركوبيفير_دوم_دوكتيب": "markupever.dom.Doctype",
    "ماركوبيفير_دوم_دوكومينت": "markupever.dom.Document",
    "ماركوبيفير_دوم_دوكومينت_إنشاء_بروسيسينج_ينستروكتيون": "markupever.dom.Document.create_processing_instruction",
    "ماركوبيفير_دوم_دوكومينت_إنشاء_دوكتيب": "markupever.dom.Document.create_doctype",
    "ماركوبيفير_دوم_دوكومينت_إنشاء_كومينت": "markupever.dom.Document.create_comment",
    "ماركوبيفير_دوم_دوكومينت_إنشاء_نص": "markupever.dom.Document.create_text",
    "ماركوبيفير_دوم_دوكومينت_إنشاء_يليمينت": "markupever.dom.Document.create_element",
    "ماركوبيفير_دوم_كومينت": "markupever.dom.Comment",
    "ماركوبيفير_دوم_نص": "markupever.dom.Text",
    "ماركوبيفير_دوم_ورديرينج": "markupever.dom.Ordering",
    "ماركوبيفير_دوم_يليمينت": "markupever.dom.Element",
    "ماركوبيفير_دوم_يليمينت_إنشاء_بروسيسينج_ينستروكتيون": "markupever.dom.Element.create_processing_instruction",
    "ماركوبيفير_دوم_يليمينت_إنشاء_دوكتيب": "markupever.dom.Element.create_doctype",
    "ماركوبيفير_دوم_يليمينت_إنشاء_كومينت": "markupever.dom.Element.create_comment",
    "ماركوبيفير_دوم_يليمينت_إنشاء_نص": "markupever.dom.Element.create_text",
    "ماركوبيفير_دوم_يليمينت_إنشاء_يليمينت": "markupever.dom.Element.create_element",
    "ماركوبيفير_يتيراتورس_آخر_تشيلدرين": "markupever.iterators.LastChildren",
    "ماركوبيفير_يتيراتورس_أول_تشيلدرين": "markupever.iterators.FirstChildren",
    "ماركوبيفير_يتيراتورس_التالي_سيبلينجس": "markupever.iterators.NextSiblings",
    "ماركوبيفير_يتيراتورس_انسيستورس": "markupever.iterators.Ancestors",
    "ماركوبيفير_يتيراتورس_بريف_سيبلينجس": "markupever.iterators.PrevSiblings",
    "ماركوبيفير_يتيراتورس_ترافيرس": "markupever.iterators.Traverse",
    "ماركوبيفير_يتيراتورس_تشيلدرين": "markupever.iterators.Children",
    "ماركوبيفير_يتيراتورس_ديسيندانتس": "markupever.iterators.Descendants",
    "ماركوبيفير_يتيراتورس_سيليكت": "markupever.iterators.Select",
    "ماركوبيفير_يتيراتورس_يدج_ترافيرس": "markupever.iterators.EdgeTraverse",
}

MARKUPEVER_CONSTS = {
    "ماركوبيفير_دوم_ورديرينج_AFTER": "markupever.dom.Ordering.AFTER",
    "ماركوبيفير_دوم_ورديرينج_ألحق": "markupever.dom.Ordering.APPEND",
    "ماركوبيفير_دوم_ورديرينج_بريبيند": "markupever.dom.Ordering.PREPEND",
    "ماركوبيفير_دوم_ورديرينج_قبل": "markupever.dom.Ordering.BEFORE",
    "ماركوبيفير_كويركس_MODE_FULL": "markupever.QUIRKS_MODE_FULL",
    "ماركوبيفير_كويركس_MODE_OFF": "markupever.QUIRKS_MODE_OFF",
    "ماركوبيفير_كويركس_MODE_ليميتيد": "markupever.QUIRKS_MODE_LIMITED",
}

IMPORT_MODULES = ['markupever', 'markupever.dom', 'markupever.iterators', 'markupever.parser']
IMPORT_CHECK = r"(?<![\w.])(?:markupever)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARKUPEVER_HELP = [
    "# markupever - مكتبة markupever للغة APL",
]

_MARKUPEVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _markupever_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARKUPEVER_CONSTS:
        return MARKUPEVER_CONSTS[word]
    if word in MARKUPEVER_FUNCS:
        return MARKUPEVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARKUPEVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARKUPEVER_TOKEN.sub(_markupever_replace, text)
