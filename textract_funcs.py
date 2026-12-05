"""مولّد تلقائياً — مكتبة textract لـ APL.

مكتبة textract للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textract، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTRACT_FUNCS = {
    "تيكستراكت_بارسيرس_اوديو_بارسير": "textract.parsers.audio.Parser",
    "تيكستراكت_بارسيرس_اوديو_بارسير_كونفيرت_إلى_واف": "textract.parsers.audio.Parser.convert_to_wav",
    "تيكستراكت_بارسيرس_اوديو_بارسير_يكستراكت": "textract.parsers.audio.Parser.extract",
    "تيكستراكت_بارسيرس_بتكس_بارسير_بارسير": "textract.parsers.pptx_parser.Parser",
    "تيكستراكت_بارسيرس_بتكس_بارسير_بارسير_يكستراكت": "textract.parsers.pptx_parser.Parser.extract",
    "تيكستراكت_بارسيرس_بدف_بارسير_بارسير": "textract.parsers.pdf_parser.Parser",
    "تيكستراكت_بارسيرس_بدف_بارسير_بارسير_يكستراكت": "textract.parsers.pdf_parser.Parser.extract",
    "تيكستراكت_بارسيرس_بدف_بارسير_بارسير_يكستراكت_بدفتوتيكست": "textract.parsers.pdf_parser.Parser.extract_pdftotext",
    "تيكستراكت_بارسيرس_بدف_بارسير_بارسير_يكستراكت_بدفمينير": "textract.parsers.pdf_parser.Parser.extract_pdfminer",
    "تيكستراكت_بارسيرس_بدف_بارسير_بارسير_يكستراكت_تيسيراكت": "textract.parsers.pdf_parser.Parser.extract_tesseract",
    "تيكستراكت_بارسيرس_بروسيس": "textract.parsers.process",
    "تيكستراكت_بارسيرس_بس_بارسير_بارسير": "textract.parsers.ps_parser.Parser",
    "تيكستراكت_بارسيرس_بس_بارسير_بارسير_يكستراكت": "textract.parsers.ps_parser.Parser.extract",
    "تيكستراكت_بارسيرس_بسف_بارسير_بارسير": "textract.parsers.psv_parser.Parser",
    "تيكستراكت_بارسيرس_تسف_بارسير_بارسير": "textract.parsers.tsv_parser.Parser",
    "تيكستراكت_بارسيرس_تكست_بارسير_بارسير": "textract.parsers.txt_parser.Parser",
    "تيكستراكت_بارسيرس_تكست_بارسير_بارسير_يكستراكت": "textract.parsers.txt_parser.Parser.extract",
    "تيكستراكت_بارسيرس_جسون_بارسير_بارسير": "textract.parsers.json_parser.Parser",
    "تيكستراكت_بارسيرس_جسون_بارسير_بارسير_جلب_نص": "textract.parsers.json_parser.Parser.get_text",
    "تيكستراكت_بارسيرس_جسون_بارسير_بارسير_يكستراكت": "textract.parsers.json_parser.Parser.extract",
    "تيكستراكت_بارسيرس_دوك_بارسير_بارسير": "textract.parsers.doc_parser.Parser",
    "تيكستراكت_بارسيرس_دوك_بارسير_بارسير_يكستراكت": "textract.parsers.doc_parser.Parser.extract",
    "تيكستراكت_بارسيرس_دوكس_بارسير_بارسير": "textract.parsers.docx_parser.Parser",
    "تيكستراكت_بارسيرس_دوكس_بارسير_بارسير_يكستراكت": "textract.parsers.docx_parser.Parser.extract",
    "تيكستراكت_بارسيرس_رتف_بارسير_بارسير": "textract.parsers.rtf_parser.Parser",
    "تيكستراكت_بارسيرس_رتف_بارسير_بارسير_يكستراكت": "textract.parsers.rtf_parser.Parser.extract",
    "تيكستراكت_بارسيرس_كسف_بارسير_بارسير": "textract.parsers.csv_parser.Parser",
    "تيكستراكت_بارسيرس_كسف_بارسير_بارسير_يكستراكت": "textract.parsers.csv_parser.Parser.extract",
    "تيكستراكت_بارسيرس_كسلسكس_بارسير_بارسير": "textract.parsers.xlsx_parser.Parser",
    "تيكستراكت_بارسيرس_كسلسكس_بارسير_بارسير_يكستراكت": "textract.parsers.xlsx_parser.Parser.extract",
    "تيكستراكت_بارسيرس_مسج_بارسير_بارسير": "textract.parsers.msg_parser.Parser",
    "تيكستراكت_بارسيرس_مسج_بارسير_بارسير_يكستراكت": "textract.parsers.msg_parser.Parser.extract",
    "تيكستراكت_بارسيرس_مسج_بارسير_ينسور_بايتات": "textract.parsers.msg_parser.ensure_bytes",
    "تيكستراكت_بارسيرس_هتمل_بارسير_بارسير": "textract.parsers.html_parser.Parser",
    "تيكستراكت_بارسيرس_هتمل_بارسير_بارسير_يكستراكت": "textract.parsers.html_parser.Parser.extract",
    "تيكستراكت_بارسيرس_وتيلس_أساس_بارسير": "textract.parsers.utils.BaseParser",
    "تيكستراكت_بارسيرس_وتيلس_أساس_بارسير_بروسيس": "textract.parsers.utils.BaseParser.process",
    "تيكستراكت_بارسيرس_وتيلس_أساس_بارسير_ديكود": "textract.parsers.utils.BaseParser.decode",
    "تيكستراكت_بارسيرس_وتيلس_أساس_بارسير_يكستراكت": "textract.parsers.utils.BaseParser.extract",
    "تيكستراكت_بارسيرس_وتيلس_أساس_بارسير_ينكود": "textract.parsers.utils.BaseParser.encode",
    "تيكستراكت_بارسيرس_وتيلس_شيل_بارسير": "textract.parsers.utils.ShellParser",
    "تيكستراكت_بارسيرس_وتيلس_شيل_بارسير_تيمب_فيلينام": "textract.parsers.utils.ShellParser.temp_filename",
    "تيكستراكت_بارسيرس_وتيلس_شيل_بارسير_شغّل": "textract.parsers.utils.ShellParser.run",
    "تيكستراكت_بارسيرس_ودت_بارسير_بارسير": "textract.parsers.odt_parser.Parser",
    "تيكستراكت_بارسيرس_ودت_بارسير_بارسير_إلى_نص": "textract.parsers.odt_parser.Parser.to_string",
    "تيكستراكت_بارسيرس_ودت_بارسير_بارسير_قن": "textract.parsers.odt_parser.Parser.qn",
    "تيكستراكت_بارسيرس_ودت_بارسير_بارسير_نص_إلى_نص": "textract.parsers.odt_parser.Parser.text_to_string",
    "تيكستراكت_بارسيرس_ودت_بارسير_بارسير_يكستراكت": "textract.parsers.odt_parser.Parser.extract",
    "تيكستراكت_بارسيرس_يبوب_بارسير_بارسير": "textract.parsers.epub_parser.Parser",
    "تيكستراكت_بارسيرس_يبوب_بارسير_بارسير_يكستراكت": "textract.parsers.epub_parser.Parser.extract",
    "تيكستراكت_بارسيرس_يماج_بارسير": "textract.parsers.image.Parser",
    "تيكستراكت_بارسيرس_يماج_بارسير_يكستراكت": "textract.parsers.image.Parser.extract",
    "تيكستراكت_بارسيرس_يمل_بارسير_بارسير": "textract.parsers.eml_parser.Parser",
    "تيكستراكت_بارسيرس_يمل_بارسير_بارسير_يكستراكت": "textract.parsers.eml_parser.Parser.extract",
    "تيكستراكت_كلي_أضف_إلى_ناميسباك_اكتيون": "textract.cli.AddToNamespaceAction",
    "تيكستراكت_كلي_جلب_بارسير": "textract.cli.get_parser",
    "تيكستراكت_كلي_ملف_نوع": "textract.cli.FileType",
    "تيكستراكت_كولورس_كولورليس": "textract.colors.colorless",
    "تيكستراكت_يكسيبتيونس_شيل_خطأ": "textract.exceptions.ShellError",
    "تيكستراكت_يكسيبتيونس_شيل_خطأ_فيليد_ميساج": "textract.exceptions.ShellError.failed_message",
    "تيكستراكت_يكسيبتيونس_شيل_خطأ_نوت_ينستاليد_ميساج": "textract.exceptions.ShellError.not_installed_message",
    "تيكستراكت_يكسيبتيونس_شيل_خطأ_هل_نوت_ينستاليد": "textract.exceptions.ShellError.is_not_installed",
    "تيكستراكت_يكسيبتيونس_كوماند_سطر_خطأ": "textract.exceptions.CommandLineError",
    "تيكستراكت_يكسيبتيونس_كوماند_سطر_خطأ_ريندير": "textract.exceptions.CommandLineError.render",
    "تيكستراكت_يكسيبتيونس_ميسينج_ملف_خطأ": "textract.exceptions.MissingFileError",
    "تيكستراكت_يكسيبتيونس_ونكنون_ميثود": "textract.exceptions.UnknownMethod",
    "تيكستراكت_يكسيبتيونس_يكستينسيون_نوت_سوبورتيد": "textract.exceptions.ExtensionNotSupported",
}

TEXTRACT_CONSTS = {
    "تيكستراكت_بارسيرس_افتراضي_اوتبوت_ينكودينج": "textract.parsers.DEFAULT_OUTPUT_ENCODING",
    "تيكستراكت_بارسيرس_افتراضي_ينكودينج": "textract.parsers.DEFAULT_ENCODING",
    "تيكستراكت_فيرسيون": "textract.VERSION",
    "تيكستراكت_كلي_افتراضي_ينكودينج": "textract.cli.DEFAULT_ENCODING",
    "تيكستراكت_كلي_فيرسيون": "textract.cli.VERSION",
}

IMPORT_MODULES = ['textract', 'textract.cli', 'textract.colors', 'textract.exceptions', 'textract.parsers', 'textract.parsers.audio', 'textract.parsers.csv_parser', 'textract.parsers.doc_parser', 'textract.parsers.docx_parser', 'textract.parsers.eml_parser', 'textract.parsers.epub_parser', 'textract.parsers.html_parser', 'textract.parsers.image', 'textract.parsers.json_parser', 'textract.parsers.msg_parser', 'textract.parsers.odt_parser', 'textract.parsers.pdf_parser', 'textract.parsers.pptx_parser', 'textract.parsers.ps_parser', 'textract.parsers.psv_parser', 'textract.parsers.rtf_parser', 'textract.parsers.tsv_parser', 'textract.parsers.txt_parser', 'textract.parsers.utils', 'textract.parsers.xlsx_parser']
IMPORT_CHECK = r"(?<![\w.])(?:textract)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTRACT_HELP = [
    "# textract - مكتبة textract للغة APL",
]

_TEXTRACT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textract_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTRACT_CONSTS:
        return TEXTRACT_CONSTS[word]
    if word in TEXTRACT_FUNCS:
        return TEXTRACT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTRACT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTRACT_TOKEN.sub(_textract_replace, text)
