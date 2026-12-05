# مكتبة textract للغة APL

مكتبة textract للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `textract`.

## التثبيت

```
عمار مكتبة تحميل textract
```

أو من داخل مشروعك:

```apl
استورد textract
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `textract`، فلازم تكون متسطبة:

```
pip install textract
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 67، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيكستراكت_بارسيرس_اوديو_بارسير` | `textract.parsers.audio.Parser` | دالة |
| `تيكستراكت_بارسيرس_اوديو_بارسير_كونفيرت_إلى_واف` | `textract.parsers.audio.Parser.convert_to_wav` | دالة |
| `تيكستراكت_بارسيرس_اوديو_بارسير_يكستراكت` | `textract.parsers.audio.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_بتكس_بارسير_بارسير` | `textract.parsers.pptx_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_بتكس_بارسير_بارسير_يكستراكت` | `textract.parsers.pptx_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_بدف_بارسير_بارسير` | `textract.parsers.pdf_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_بدف_بارسير_بارسير_يكستراكت` | `textract.parsers.pdf_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_بدف_بارسير_بارسير_يكستراكت_بدفتوتيكست` | `textract.parsers.pdf_parser.Parser.extract_pdftotext` | دالة |
| `تيكستراكت_بارسيرس_بدف_بارسير_بارسير_يكستراكت_بدفمينير` | `textract.parsers.pdf_parser.Parser.extract_pdfminer` | دالة |
| `تيكستراكت_بارسيرس_بدف_بارسير_بارسير_يكستراكت_تيسيراكت` | `textract.parsers.pdf_parser.Parser.extract_tesseract` | دالة |
| `تيكستراكت_بارسيرس_بروسيس` | `textract.parsers.process` | دالة |
| `تيكستراكت_بارسيرس_بس_بارسير_بارسير` | `textract.parsers.ps_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_بس_بارسير_بارسير_يكستراكت` | `textract.parsers.ps_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_بسف_بارسير_بارسير` | `textract.parsers.psv_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_تسف_بارسير_بارسير` | `textract.parsers.tsv_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_تكست_بارسير_بارسير` | `textract.parsers.txt_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_تكست_بارسير_بارسير_يكستراكت` | `textract.parsers.txt_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_جسون_بارسير_بارسير` | `textract.parsers.json_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_جسون_بارسير_بارسير_جلب_نص` | `textract.parsers.json_parser.Parser.get_text` | دالة |
| `تيكستراكت_بارسيرس_جسون_بارسير_بارسير_يكستراكت` | `textract.parsers.json_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_دوك_بارسير_بارسير` | `textract.parsers.doc_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_دوك_بارسير_بارسير_يكستراكت` | `textract.parsers.doc_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_دوكس_بارسير_بارسير` | `textract.parsers.docx_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_دوكس_بارسير_بارسير_يكستراكت` | `textract.parsers.docx_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_رتف_بارسير_بارسير` | `textract.parsers.rtf_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_رتف_بارسير_بارسير_يكستراكت` | `textract.parsers.rtf_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_كسف_بارسير_بارسير` | `textract.parsers.csv_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_كسف_بارسير_بارسير_يكستراكت` | `textract.parsers.csv_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_كسلسكس_بارسير_بارسير` | `textract.parsers.xlsx_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_كسلسكس_بارسير_بارسير_يكستراكت` | `textract.parsers.xlsx_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_مسج_بارسير_بارسير` | `textract.parsers.msg_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_مسج_بارسير_بارسير_يكستراكت` | `textract.parsers.msg_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_مسج_بارسير_ينسور_بايتات` | `textract.parsers.msg_parser.ensure_bytes` | دالة |
| `تيكستراكت_بارسيرس_هتمل_بارسير_بارسير` | `textract.parsers.html_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_هتمل_بارسير_بارسير_يكستراكت` | `textract.parsers.html_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_وتيلس_أساس_بارسير` | `textract.parsers.utils.BaseParser` | دالة |
| `تيكستراكت_بارسيرس_وتيلس_أساس_بارسير_بروسيس` | `textract.parsers.utils.BaseParser.process` | دالة |
| `تيكستراكت_بارسيرس_وتيلس_أساس_بارسير_ديكود` | `textract.parsers.utils.BaseParser.decode` | دالة |
| `تيكستراكت_بارسيرس_وتيلس_أساس_بارسير_يكستراكت` | `textract.parsers.utils.BaseParser.extract` | دالة |
| `تيكستراكت_بارسيرس_وتيلس_أساس_بارسير_ينكود` | `textract.parsers.utils.BaseParser.encode` | دالة |
| `تيكستراكت_بارسيرس_وتيلس_شيل_بارسير` | `textract.parsers.utils.ShellParser` | دالة |
| `تيكستراكت_بارسيرس_وتيلس_شيل_بارسير_تيمب_فيلينام` | `textract.parsers.utils.ShellParser.temp_filename` | دالة |
| `تيكستراكت_بارسيرس_وتيلس_شيل_بارسير_شغّل` | `textract.parsers.utils.ShellParser.run` | دالة |
| `تيكستراكت_بارسيرس_ودت_بارسير_بارسير` | `textract.parsers.odt_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_ودت_بارسير_بارسير_إلى_نص` | `textract.parsers.odt_parser.Parser.to_string` | دالة |
| `تيكستراكت_بارسيرس_ودت_بارسير_بارسير_قن` | `textract.parsers.odt_parser.Parser.qn` | دالة |
| `تيكستراكت_بارسيرس_ودت_بارسير_بارسير_نص_إلى_نص` | `textract.parsers.odt_parser.Parser.text_to_string` | دالة |
| `تيكستراكت_بارسيرس_ودت_بارسير_بارسير_يكستراكت` | `textract.parsers.odt_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_يبوب_بارسير_بارسير` | `textract.parsers.epub_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_يبوب_بارسير_بارسير_يكستراكت` | `textract.parsers.epub_parser.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_يماج_بارسير` | `textract.parsers.image.Parser` | دالة |
| `تيكستراكت_بارسيرس_يماج_بارسير_يكستراكت` | `textract.parsers.image.Parser.extract` | دالة |
| `تيكستراكت_بارسيرس_يمل_بارسير_بارسير` | `textract.parsers.eml_parser.Parser` | دالة |
| `تيكستراكت_بارسيرس_يمل_بارسير_بارسير_يكستراكت` | `textract.parsers.eml_parser.Parser.extract` | دالة |
| `تيكستراكت_كلي_أضف_إلى_ناميسباك_اكتيون` | `textract.cli.AddToNamespaceAction` | دالة |
| `تيكستراكت_كلي_جلب_بارسير` | `textract.cli.get_parser` | دالة |
| `تيكستراكت_كلي_ملف_نوع` | `textract.cli.FileType` | دالة |
| `تيكستراكت_كولورس_كولورليس` | `textract.colors.colorless` | دالة |
| `تيكستراكت_يكسيبتيونس_شيل_خطأ` | `textract.exceptions.ShellError` | دالة |
| `تيكستراكت_يكسيبتيونس_شيل_خطأ_فيليد_ميساج` | `textract.exceptions.ShellError.failed_message` | دالة |
| `تيكستراكت_يكسيبتيونس_شيل_خطأ_نوت_ينستاليد_ميساج` | `textract.exceptions.ShellError.not_installed_message` | دالة |
| `تيكستراكت_يكسيبتيونس_شيل_خطأ_هل_نوت_ينستاليد` | `textract.exceptions.ShellError.is_not_installed` | دالة |
| `تيكستراكت_يكسيبتيونس_كوماند_سطر_خطأ` | `textract.exceptions.CommandLineError` | دالة |
| `تيكستراكت_يكسيبتيونس_كوماند_سطر_خطأ_ريندير` | `textract.exceptions.CommandLineError.render` | دالة |
| `تيكستراكت_يكسيبتيونس_ميسينج_ملف_خطأ` | `textract.exceptions.MissingFileError` | دالة |
| `تيكستراكت_يكسيبتيونس_ونكنون_ميثود` | `textract.exceptions.UnknownMethod` | دالة |
| `تيكستراكت_يكسيبتيونس_يكستينسيون_نوت_سوبورتيد` | `textract.exceptions.ExtensionNotSupported` | دالة |
| `تيكستراكت_بارسيرس_افتراضي_اوتبوت_ينكودينج` | `textract.parsers.DEFAULT_OUTPUT_ENCODING` | ثابت |
| `تيكستراكت_بارسيرس_افتراضي_ينكودينج` | `textract.parsers.DEFAULT_ENCODING` | ثابت |
| `تيكستراكت_فيرسيون` | `textract.VERSION` | ثابت |
| `تيكستراكت_كلي_افتراضي_ينكودينج` | `textract.cli.DEFAULT_ENCODING` | ثابت |
| `تيكستراكت_كلي_فيرسيون` | `textract.cli.VERSION` | ثابت |
