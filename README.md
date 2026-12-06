# مكتبة markupever للغة APL

مكتبة markupever للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `markupever`.

## التثبيت

```
عمار مكتبة تحميل markupever
```

أو من داخل مشروعك:

```apl
استورد markupever
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `markupever`، فلازم تكون متسطبة:

```
pip install markupever
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 75، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ماركوبيفير_بارسير_بارس` | `markupever.parser.parse` | دالة |
| `ماركوبيفير_بارسير_بارس_ملف` | `markupever.parser.parse_file` | دالة |
| `ماركوبيفير_بارسير_بارسير` | `markupever.parser.Parser` | دالة |
| `ماركوبيفير_بارسير_بارسير_اكتب` | `markupever.parser.Parser.write` | دالة |
| `ماركوبيفير_بارسير_بارسير_بروسيس` | `markupever.parser.Parser.process` | دالة |
| `ماركوبيفير_بارسير_بارسير_فينيش` | `markupever.parser.Parser.finish` | دالة |
| `ماركوبيفير_بارسير_بارسير_وريتابل` | `markupever.parser.Parser.writable` | دالة |
| `ماركوبيفير_بارسير_بارسير_يرورس` | `markupever.parser.Parser.errors` | دالة |
| `ماركوبيفير_بارسير_بارسير_ينتو_دوم` | `markupever.parser.Parser.into_dom` | دالة |
| `ماركوبيفير_دوم_أساس_نود` | `markupever.dom.BaseNode` | دالة |
| `ماركوبيفير_دوم_أساس_نود_آخر_تشيلدرين` | `markupever.dom.BaseNode.last_children` | دالة |
| `ماركوبيفير_دوم_أساس_نود_أول_تشيلدرين` | `markupever.dom.BaseNode.first_children` | دالة |
| `ماركوبيفير_دوم_أساس_نود_اتاتش` | `markupever.dom.BaseNode.attach` | دالة |
| `ماركوبيفير_دوم_أساس_نود_التالي_سيبلينجس` | `markupever.dom.BaseNode.next_siblings` | دالة |
| `ماركوبيفير_دوم_أساس_نود_انسيستورس` | `markupever.dom.BaseNode.ancestors` | دالة |
| `ماركوبيفير_دوم_أساس_نود_بريف_سيبلينجس` | `markupever.dom.BaseNode.prev_siblings` | دالة |
| `ماركوبيفير_دوم_أساس_نود_ترافيرس` | `markupever.dom.BaseNode.traverse` | دالة |
| `ماركوبيفير_دوم_أساس_نود_تري` | `markupever.dom.BaseNode.tree` | دالة |
| `ماركوبيفير_دوم_أساس_نود_تشيلدرين` | `markupever.dom.BaseNode.children` | دالة |
| `ماركوبيفير_دوم_أساس_نود_ديتاتش` | `markupever.dom.BaseNode.detach` | دالة |
| `ماركوبيفير_دوم_أساس_نود_ديسيندانتس` | `markupever.dom.BaseNode.descendants` | دالة |
| `ماركوبيفير_دوم_أساس_نود_سترينجس` | `markupever.dom.BaseNode.strings` | دالة |
| `ماركوبيفير_دوم_أساس_نود_سيرياليز` | `markupever.dom.BaseNode.serialize` | دالة |
| `ماركوبيفير_دوم_أساس_نود_سيرياليز_بايتات` | `markupever.dom.BaseNode.serialize_bytes` | دالة |
| `ماركوبيفير_دوم_أساس_نود_سيليكت` | `markupever.dom.BaseNode.select` | دالة |
| `ماركوبيفير_دوم_أساس_نود_سيليكت_واحد` | `markupever.dom.BaseNode.select_one` | دالة |
| `ماركوبيفير_دوم_أساس_نود_نص` | `markupever.dom.BaseNode.text` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة` | `markupever.dom.AttrsList` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_أدرج` | `markupever.dom.AttrsList.insert` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_ألحق` | `markupever.dom.AttrsList.append` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_احذف` | `markupever.dom.AttrsList.remove` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_اسحب` | `markupever.dom.AttrsList.pop` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_اعكس` | `markupever.dom.AttrsList.reverse` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_امسح` | `markupever.dom.AttrsList.clear` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_جلب` | `markupever.dom.AttrsList.get` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_ديدوب` | `markupever.dom.AttrsList.dedup` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_عناصر` | `markupever.dom.AttrsList.items` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_فهرس` | `markupever.dom.AttrsList.index` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_قيم` | `markupever.dom.AttrsList.values` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_مدّد` | `markupever.dom.AttrsList.extend` | دالة |
| `ماركوبيفير_دوم_اترس_قائمة_مفاتيح` | `markupever.dom.AttrsList.keys` | دالة |
| `ماركوبيفير_دوم_بروسيسينج_ينستروكتيون` | `markupever.dom.ProcessingInstruction` | دالة |
| `ماركوبيفير_دوم_تري_دوم` | `markupever.dom.TreeDom` | دالة |
| `ماركوبيفير_دوم_تري_دوم_روت` | `markupever.dom.TreeDom.root` | دالة |
| `ماركوبيفير_دوم_تري_دوم_سيرياليز` | `markupever.dom.TreeDom.serialize` | دالة |
| `ماركوبيفير_دوم_تري_دوم_سيرياليز_بايتات` | `markupever.dom.TreeDom.serialize_bytes` | دالة |
| `ماركوبيفير_دوم_تري_دوم_سيليكت` | `markupever.dom.TreeDom.select` | دالة |
| `ماركوبيفير_دوم_تري_دوم_سيليكت_واحد` | `markupever.dom.TreeDom.select_one` | دالة |
| `ماركوبيفير_دوم_تري_دوم_ناميسباسيس` | `markupever.dom.TreeDom.namespaces` | دالة |
| `ماركوبيفير_دوم_دوكتيب` | `markupever.dom.Doctype` | دالة |
| `ماركوبيفير_دوم_دوكومينت` | `markupever.dom.Document` | دالة |
| `ماركوبيفير_دوم_دوكومينت_إنشاء_بروسيسينج_ينستروكتيون` | `markupever.dom.Document.create_processing_instruction` | دالة |
| `ماركوبيفير_دوم_دوكومينت_إنشاء_دوكتيب` | `markupever.dom.Document.create_doctype` | دالة |
| `ماركوبيفير_دوم_دوكومينت_إنشاء_كومينت` | `markupever.dom.Document.create_comment` | دالة |
| `ماركوبيفير_دوم_دوكومينت_إنشاء_نص` | `markupever.dom.Document.create_text` | دالة |
| `ماركوبيفير_دوم_دوكومينت_إنشاء_يليمينت` | `markupever.dom.Document.create_element` | دالة |
| `ماركوبيفير_دوم_كومينت` | `markupever.dom.Comment` | دالة |
| `ماركوبيفير_دوم_نص` | `markupever.dom.Text` | دالة |
| `ماركوبيفير_دوم_ورديرينج` | `markupever.dom.Ordering` | دالة |
| `ماركوبيفير_دوم_يليمينت` | `markupever.dom.Element` | دالة |
| `ماركوبيفير_دوم_يليمينت_إنشاء_بروسيسينج_ينستروكتيون` | `markupever.dom.Element.create_processing_instruction` | دالة |
| `ماركوبيفير_دوم_يليمينت_إنشاء_دوكتيب` | `markupever.dom.Element.create_doctype` | دالة |
| `ماركوبيفير_دوم_يليمينت_إنشاء_كومينت` | `markupever.dom.Element.create_comment` | دالة |
| `ماركوبيفير_دوم_يليمينت_إنشاء_نص` | `markupever.dom.Element.create_text` | دالة |
| `ماركوبيفير_دوم_يليمينت_إنشاء_يليمينت` | `markupever.dom.Element.create_element` | دالة |
| `ماركوبيفير_يتيراتورس_آخر_تشيلدرين` | `markupever.iterators.LastChildren` | دالة |
| `ماركوبيفير_يتيراتورس_أول_تشيلدرين` | `markupever.iterators.FirstChildren` | دالة |
| `ماركوبيفير_يتيراتورس_التالي_سيبلينجس` | `markupever.iterators.NextSiblings` | دالة |
| `ماركوبيفير_يتيراتورس_انسيستورس` | `markupever.iterators.Ancestors` | دالة |
| `ماركوبيفير_يتيراتورس_بريف_سيبلينجس` | `markupever.iterators.PrevSiblings` | دالة |
| `ماركوبيفير_يتيراتورس_ترافيرس` | `markupever.iterators.Traverse` | دالة |
| `ماركوبيفير_يتيراتورس_تشيلدرين` | `markupever.iterators.Children` | دالة |
| `ماركوبيفير_يتيراتورس_ديسيندانتس` | `markupever.iterators.Descendants` | دالة |
| `ماركوبيفير_يتيراتورس_سيليكت` | `markupever.iterators.Select` | دالة |
| `ماركوبيفير_يتيراتورس_يدج_ترافيرس` | `markupever.iterators.EdgeTraverse` | دالة |
| `ماركوبيفير_دوم_ورديرينج_AFTER` | `markupever.dom.Ordering.AFTER` | ثابت |
| `ماركوبيفير_دوم_ورديرينج_ألحق` | `markupever.dom.Ordering.APPEND` | ثابت |
| `ماركوبيفير_دوم_ورديرينج_بريبيند` | `markupever.dom.Ordering.PREPEND` | ثابت |
| `ماركوبيفير_دوم_ورديرينج_قبل` | `markupever.dom.Ordering.BEFORE` | ثابت |
| `ماركوبيفير_كويركس_MODE_FULL` | `markupever.QUIRKS_MODE_FULL` | ثابت |
| `ماركوبيفير_كويركس_MODE_OFF` | `markupever.QUIRKS_MODE_OFF` | ثابت |
| `ماركوبيفير_كويركس_MODE_ليميتيد` | `markupever.QUIRKS_MODE_LIMITED` | ثابت |
