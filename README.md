# مكتبة jsonc_parser للغة APL

مكتبة jsonc_parser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonc_parser`.

## التثبيت

```
عمار مكتبة تحميل jsonc_parser
```

أو من داخل مشروعك:

```apl
استورد jsonc_parser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonc_parser`، فلازم تكون متسطبة:

```
pip install jsonc-parser
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 8، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونك_بارسير_بارسير_جسونك_بارسير` | `jsonc_parser.parser.JsoncParser` | دالة |
| `جسونك_بارسير_بارسير_جسونك_بارسير_بارس_ملف` | `jsonc_parser.parser.JsoncParser.parse_file` | دالة |
| `جسونك_بارسير_بارسير_جسونك_بارسير_بارس_نص` | `jsonc_parser.parser.JsoncParser.parse_str` | دالة |
| `جسونك_بارسير_بارسير_جسونك_بارسير_كونفيرت_إلى_جسون` | `jsonc_parser.parser.JsoncParser.convert_to_json` | دالة |
| `جسونك_بارسير_بارسير_جسونك_بارسير_كونفيرت_إلى_جسونك` | `jsonc_parser.parser.JsoncParser.convert_to_jsonc` | دالة |
| `جسونك_بارسير_يرورس_بارسير_خطأ` | `jsonc_parser.errors.ParserError` | دالة |
| `جسونك_بارسير_يرورس_فونكتيون_باراميتير_خطأ` | `jsonc_parser.errors.FunctionParameterError` | دالة |
| `جسونك_بارسير_يرورس_ملف_خطأ` | `jsonc_parser.errors.FileError` | دالة |
