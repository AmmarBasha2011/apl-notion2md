"""مولّد تلقائياً — مكتبة notion2md لـ APL.

مكتبة notion2md للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية notion2md، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOTION2MD_FUNCS = {
    "نوتيون_2_مد_إعداد_إعداد": "notion2md.config.Config",
    "نوتيون_2_مد_كونسول_ابليكاتيون_ابليكاتيون": "notion2md.console.application.Application",
    "نوتيون_2_مد_كونسول_ابليكاتيون_ابليكاتيون_إنشاء_يو": "notion2md.console.application.Application.create_io",
    "نوتيون_2_مد_كونسول_ابليكاتيون_مين": "notion2md.console.application.main",
    "نوتيون_2_مد_كونسول_فورماتير_خطأ": "notion2md.console.formatter.error",
    "نوتيون_2_مد_كونسول_فورماتير_ستاتوس": "notion2md.console.formatter.status",
    "نوتيون_2_مد_كونسول_فورماتير_سوكسيس": "notion2md.console.formatter.success",
    "نوتيون_2_مد_كونسول_وي_ينديكاتور_بروجريس": "notion2md.console.ui.indicator.progress",
    "نوتيون_2_مد_كونسول_وي_ينديكاتور_ينديكاتور": "notion2md.console.ui.indicator.Indicator",
    "نوتيون_2_مد_كونفيرتور_بلوك_إلى_دو": "notion2md.convertor.block.to_do",
    "نوتيون_2_مد_كونفيرتور_بلوك_باراجراف": "notion2md.convertor.block.paragraph",
    "نوتيون_2_مد_كونفيرتور_بلوك_بلانك": "notion2md.convertor.block.blank",
    "نوتيون_2_مد_كونفيرتور_بلوك_بلوك_كونفيرتور": "notion2md.convertor.block.BlockConvertor",
    "نوتيون_2_مد_كونفيرتور_بلوك_بلوك_كونفيرتور_إلى_نص": "notion2md.convertor.block.BlockConvertor.to_string",
    "نوتيون_2_مد_كونفيرتور_بلوك_بلوك_كونفيرتور_إنشاء_تابل": "notion2md.convertor.block.BlockConvertor.create_table",
    "نوتيون_2_مد_كونفيرتور_بلوك_بلوك_كونفيرتور_دونلود_ملف": "notion2md.convertor.block.BlockConvertor.download_file",
    "نوتيون_2_مد_كونفيرتور_بلوك_بلوك_كونفيرتور_كوليكت_معلومات": "notion2md.convertor.block.BlockConvertor.collect_info",
    "نوتيون_2_مد_كونفيرتور_بلوك_بلوك_كونفيرتور_كونفيرت": "notion2md.convertor.block.BlockConvertor.convert",
    "نوتيون_2_مد_كونفيرتور_بلوك_بلوك_كونفيرتور_كونفيرت_بلوك": "notion2md.convertor.block.BlockConvertor.convert_block",
    "نوتيون_2_مد_كونفيرتور_بلوك_بوكمارك": "notion2md.convertor.block.bookmark",
    "نوتيون_2_مد_كونفيرتور_بلوك_بوليتيد_قائمة_عنصر": "notion2md.convertor.block.bulleted_list_item",
    "نوتيون_2_مد_كونفيرتور_بلوك_تابل_رو": "notion2md.convertor.block.table_row",
    "نوتيون_2_مد_كونفيرتور_بلوك_تشيك_بلوك_هل_بلانك": "notion2md.convertor.block.check_block_is_blank",
    "نوتيون_2_مد_كونفيرتور_بلوك_ديفيدير": "notion2md.convertor.block.divider",
    "نوتيون_2_مد_كونفيرتور_بلوك_سينسيد_بلوك": "notion2md.convertor.block.synced_block",
    "نوتيون_2_مد_كونفيرتور_بلوك_كالاوت": "notion2md.convertor.block.callout",
    "نوتيون_2_مد_كونفيرتور_بلوك_كوت": "notion2md.convertor.block.quote",
    "نوتيون_2_مد_كونفيرتور_بلوك_كود": "notion2md.convertor.block.code",
    "نوتيون_2_مد_كونفيرتور_بلوك_ملف": "notion2md.convertor.block.file",
    "نوتيون_2_مد_كونفيرتور_بلوك_نومبيريد_قائمة_عنصر": "notion2md.convertor.block.numbered_list_item",
    "نوتيون_2_مد_كونفيرتور_بلوك_هيدينج_1": "notion2md.convertor.block.heading_1",
    "نوتيون_2_مد_كونفيرتور_بلوك_هيدينج_2": "notion2md.convertor.block.heading_2",
    "نوتيون_2_مد_كونفيرتور_بلوك_هيدينج_3": "notion2md.convertor.block.heading_3",
    "نوتيون_2_مد_كونفيرتور_بلوك_يكواتيون": "notion2md.convertor.block.equation",
    "نوتيون_2_مد_كونفيرتور_بلوك_يماج": "notion2md.convertor.block.image",
    "نوتيون_2_مد_كونفيرتور_بلوك_يمبيد": "notion2md.convertor.block.embed",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_باج": "notion2md.convertor.richtext.page",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_بولد": "notion2md.convertor.richtext.bold",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_تاريخ": "notion2md.convertor.richtext.date",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_داتاباس": "notion2md.convertor.richtext.database",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_ريتشتيكست_كلمة_كونفيرتير": "notion2md.convertor.richtext.richtext_word_converter",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_ريتشتيكست_كونفيرتور": "notion2md.convertor.richtext.richtext_convertor",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_ستريكيثراوغ": "notion2md.convertor.richtext.strikethrough",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_كود": "notion2md.convertor.richtext.code",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_كولور": "notion2md.convertor.richtext.color",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_مينتيون_ينفورماتيون": "notion2md.convertor.richtext.mention_information",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_نص_لينك": "notion2md.convertor.richtext.text_link",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_وسير": "notion2md.convertor.richtext.user",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_ونديرلين": "notion2md.convertor.richtext.underline",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_يتاليك": "notion2md.convertor.richtext.italic",
    "نوتيون_2_مد_كونفيرتور_ريتشتيكست_يكواتيون": "notion2md.convertor.richtext.equation",
    "نوتيون_2_مد_نوتيون_ابي_سينجليتون": "notion2md.notion_api.singleton",
    "نوتيون_2_مد_وتيل_اضمم_دير": "notion2md.util.zip_dir",
    "نوتيون_2_مد_يكسبورتير_بلوك_CLI_يكسبورتير": "notion2md.exporter.block.CLIExporter",
    "نوتيون_2_مد_يكسبورتير_بلوك_CLI_يكسبورتير_يكسبورت": "notion2md.exporter.block.CLIExporter.export",
    "نوتيون_2_مد_يكسبورتير_بلوك_ماركدون_يكسبورتير": "notion2md.exporter.block.MarkdownExporter",
    "نوتيون_2_مد_يكسبورتير_بلوك_ماركدون_يكسبورتير_يكسبورت": "notion2md.exporter.block.MarkdownExporter.export",
    "نوتيون_2_مد_يكسبورتير_بلوك_نص_يكسبورتير": "notion2md.exporter.block.StringExporter",
    "نوتيون_2_مد_يكسبورتير_بلوك_نص_يكسبورتير_يكسبورت": "notion2md.exporter.block.StringExporter.export",
    "نوتيون_2_مد_يكسبورتير_بلوك_يكسبورتير": "notion2md.exporter.block.Exporter",
    "نوتيون_2_مد_يكسبورتير_بلوك_يكسبورتير_إنشاء_ديريكتوريس": "notion2md.exporter.block.Exporter.create_directories",
    "نوتيون_2_مد_يكسبورتير_بلوك_يكسبورتير_جلب_بلوكس": "notion2md.exporter.block.Exporter.get_blocks",
    "نوتيون_2_مد_يكسبورتير_بلوك_يكسبورتير_ماك_اضمم": "notion2md.exporter.block.Exporter.make_zip",
    "نوتيون_2_مد_يكسبورتير_بلوك_يكسبورتير_يكسبورت": "notion2md.exporter.block.Exporter.export",
    "نوتيون_2_مد_يكسيبتيونس_ميسينج_تارجيت_ID_خطأ": "notion2md.exceptions.MissingTargetIDError",
    "نوتيون_2_مد_يكسيبتيونس_ميسينج_توكين_خطأ": "notion2md.exceptions.MissingTokenError",
}

NOTION2MD_CONSTS = {
    "نوتيون_2_مد_وتيل_ZIP_ديفلاتيد": "notion2md.util.ZIP_DEFLATED",
}

IMPORT_MODULES = ['notion2md', 'notion2md.config', 'notion2md.console.application', 'notion2md.console.formatter', 'notion2md.console.ui.indicator', 'notion2md.convertor.block', 'notion2md.convertor.richtext', 'notion2md.exceptions', 'notion2md.exporter.block', 'notion2md.notion_api', 'notion2md.util']
IMPORT_CHECK = r"(?<![\w.])(?:notion2md)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOTION2MD_HELP = [
    "# notion2md - مكتبة notion2md للغة APL",
]

_NOTION2MD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _notion2md_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOTION2MD_CONSTS:
        return NOTION2MD_CONSTS[word]
    if word in NOTION2MD_FUNCS:
        return NOTION2MD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOTION2MD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOTION2MD_TOKEN.sub(_notion2md_replace, text)
