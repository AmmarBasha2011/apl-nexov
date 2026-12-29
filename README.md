Last updated: 2026-12-08

# مكتبة nexov للغة APL

مكتبة NeXov للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `NeXov`.

## التثبيت

```
عمار مكتبة تحميل nexov
```

أو من داخل مشروعك:

```apl
استورد NeXov
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `NeXov`، فلازم تكون متسطبة:

```
pip install NeXov
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 14، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ني_كسوف_توكينيزير_حرف_قسّم` | `NeXov.tokenizer.char_split` | دالة |
| `ني_كسوف_توكينيزير_ميكاب_قسّم` | `NeXov.tokenizer.mecab_split` | دالة |
| `ني_كسوف_كلي_شغّل_توكينيز` | `NeXov.cli.run_tokenize` | دالة |
| `ني_كسوف_كلي_شغّل_جينيرات` | `NeXov.cli.run_generate` | دالة |
| `ني_كسوف_كلي_شغّل_فيسواليز` | `NeXov.cli.run_visualize` | دالة |
| `ني_كسوف_كلي_مين` | `NeXov.cli.main` | دالة |
| `ني_كسوف_كور_ماركوف_موديل` | `NeXov.core.MarkovModel` | دالة |
| `ني_كسوف_كور_ماركوف_موديل_بويلد` | `NeXov.core.MarkovModel.build` | دالة |
| `ني_كسوف_كور_ماركوف_موديل_جينيرات` | `NeXov.core.MarkovModel.generate` | دالة |
| `ني_كسوف_كور_ماركوف_موديل_حمّل_بيكل` | `NeXov.core.MarkovModel.load_pickle` | دالة |
| `ني_كسوف_كور_ماركوف_موديل_حمّل_جسون` | `NeXov.core.MarkovModel.load_json` | دالة |
| `ني_كسوف_كور_ماركوف_موديل_ساف_بيكل` | `NeXov.core.MarkovModel.save_pickle` | دالة |
| `ني_كسوف_كور_ماركوف_موديل_ساف_جسون` | `NeXov.core.MarkovModel.save_json` | دالة |
| `ني_كسوف_كور_ماركوف_موديل_فيسواليز` | `NeXov.core.MarkovModel.visualize` | دالة |
