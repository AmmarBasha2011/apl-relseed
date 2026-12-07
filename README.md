# مكتبة relseed للغة APL

مكتبة relseed للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `relseed`.

## التثبيت

```
عمار مكتبة تحميل relseed
```

أو من داخل مشروعك:

```apl
استورد relseed
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `relseed`، فلازم تكون متسطبة:

```
pip install relseed
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 63، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريلسيد_أنواع_جين_آخر_اسم` | `relseed.types.gen_last_name` | دالة |
| `ريلسيد_أنواع_جين_أول_اسم` | `relseed.types.gen_first_name` | دالة |
| `ريلسيد_أنواع_جين_ادريس` | `relseed.types.gen_address` | دالة |
| `ريلسيد_أنواع_جين_اسم` | `relseed.types.gen_name` | دالة |
| `ريلسيد_أنواع_جين_اضمم` | `relseed.types.gen_zip` | دالة |
| `ريلسيد_أنواع_جين_تاريخ` | `relseed.types.gen_date` | دالة |
| `ريلسيد_أنواع_جين_تاريخ_ووقت` | `relseed.types.gen_datetime` | دالة |
| `ريلسيد_أنواع_جين_حالة` | `relseed.types.gen_state` | دالة |
| `ريلسيد_أنواع_جين_حالة_ابر` | `relseed.types.gen_state_abbr` | دالة |
| `ريلسيد_أنواع_جين_ديسيمال` | `relseed.types.gen_decimal` | دالة |
| `ريلسيد_أنواع_جين_ستريت` | `relseed.types.gen_street` | دالة |
| `ريلسيد_أنواع_جين_سيتي` | `relseed.types.gen_city` | دالة |
| `ريلسيد_أنواع_جين_صحيح` | `relseed.types.gen_int` | دالة |
| `ريلسيد_أنواع_جين_عشري` | `relseed.types.gen_float` | دالة |
| `ريلسيد_أنواع_جين_فك` | `relseed.types.gen_fk` | دالة |
| `ريلسيد_أنواع_جين_فون` | `relseed.types.gen_phone` | دالة |
| `ريلسيد_أنواع_جين_كاونتري` | `relseed.types.gen_country` | دالة |
| `ريلسيد_أنواع_جين_كومباني` | `relseed.types.gen_company` | دالة |
| `ريلسيد_أنواع_جين_كونست` | `relseed.types.gen_const` | دالة |
| `ريلسيد_أنواع_جين_منطقي` | `relseed.types.gen_bool` | دالة |
| `ريلسيد_أنواع_جين_نص` | `relseed.types.gen_string` | دالة |
| `ريلسيد_أنواع_جين_نص_2` | `relseed.types.gen_text` | دالة |
| `ريلسيد_أنواع_جين_ورل` | `relseed.types.gen_url` | دالة |
| `ريلسيد_أنواع_جين_ويد` | `relseed.types.gen_uuid` | دالة |
| `ريلسيد_أنواع_جين_يبف_4` | `relseed.types.gen_ipv4` | دالة |
| `ريلسيد_أنواع_جين_يد` | `relseed.types.gen_id` | دالة |
| `ريلسيد_أنواع_جين_يميل` | `relseed.types.gen_email` | دالة |
| `ريلسيد_أنواع_جين_ينوم` | `relseed.types.gen_enum` | دالة |
| `ريلسيد_أنواع_جينيرات_قيمة` | `relseed.types.generate_value` | دالة |
| `ريلسيد_أنواع_دراو_كونتيكست` | `relseed.types.DrawContext` | دالة |
| `ريلسيد_بروفيل_اكتب_بروفيل` | `relseed.profile.write_profile` | دالة |
| `ريلسيد_بروفيل_بروفيل_كسف` | `relseed.profile.profile_csv` | دالة |
| `ريلسيد_بروفيل_بروفيل_مسار` | `relseed.profile.profile_path` | دالة |
| `ريلسيد_بروفيل_كولومن_إحصاءات` | `relseed.profile.ColumnStats` | دالة |
| `ريلسيد_تشيك_حمّل_روس` | `relseed.check.load_rows` | دالة |
| `ريلسيد_تشيك_فيندينج` | `relseed.check.Finding` | دالة |
| `ريلسيد_تشيك_ليك_تشيك` | `relseed.check.leak_check` | دالة |
| `ريلسيد_تشيك_ليك_ريبورت` | `relseed.check.LeakReport` | دالة |
| `ريلسيد_تشيك_ليك_ريبورت_إلى_قاموس` | `relseed.check.LeakReport.to_dict` | دالة |
| `ريلسيد_تشيك_ليك_ريبورت_فورمات_نص` | `relseed.check.LeakReport.format_text` | دالة |
| `ريلسيد_ستشيما_بارس_ستشيما` | `relseed.schema.parse_schema` | دالة |
| `ريلسيد_ستشيما_بارس_نولابل` | `relseed.schema.parse_nullable` | دالة |
| `ريلسيد_ستشيما_تابل` | `relseed.schema.Table` | دالة |
| `ريلسيد_ستشيما_تابل_إلى_قاموس` | `relseed.schema.Table.to_dict` | دالة |
| `ريلسيد_ستشيما_تابل_فيلد_طبّق` | `relseed.schema.Table.field_map` | دالة |
| `ريلسيد_ستشيما_تكرار_تابل_ناميس` | `relseed.schema.iter_table_names` | دالة |
| `ريلسيد_ستشيما_توبولوجيكال_تابليس` | `relseed.schema.topological_tables` | دالة |
| `ريلسيد_ستشيما_حمّل_ستشيما` | `relseed.schema.load_schema` | دالة |
| `ريلسيد_ستشيما_ستشيما` | `relseed.schema.Schema` | دالة |
| `ريلسيد_ستشيما_ستشيما_إلى_قاموس` | `relseed.schema.Schema.to_dict` | دالة |
| `ريلسيد_ستشيما_ستشيما_تابل_طبّق` | `relseed.schema.Schema.table_map` | دالة |
| `ريلسيد_ستشيما_فرّغ_ستشيما` | `relseed.schema.dump_schema` | دالة |
| `ريلسيد_ستشيما_فيلد` | `relseed.schema.Field` | دالة |
| `ريلسيد_ستشيما_فيلد_إلى_قاموس` | `relseed.schema.Field.to_dict` | دالة |
| `ريلسيد_ستشيما_هل_يدينت` | `relseed.schema.is_ident` | دالة |
| `ريلسيد_كلي_مين` | `relseed.cli.main` | دالة |
| `ريلسيد_وريتيرس_اكتب_باركويت` | `relseed.writers.write_parquet` | دالة |
| `ريلسيد_وريتيرس_اكتب_تابليس` | `relseed.writers.write_tables` | دالة |
| `ريلسيد_وريتيرس_اكتب_جسونل` | `relseed.writers.write_jsonl` | دالة |
| `ريلسيد_وريتيرس_اكتب_سقل` | `relseed.writers.write_sql` | دالة |
| `ريلسيد_وريتيرس_اكتب_كسف` | `relseed.writers.write_csv` | دالة |
| `ريلسيد_وريتيرس_كولومنس_فروم_ستشيما` | `relseed.writers.columns_from_schema` | دالة |
| `ريلسيد_يرورس_ريل_سيد_خطأ` | `relseed.errors.RelSeedError` | دالة |
| `ريلسيد_أنواع_PHONE_AREA` | `relseed.types.PHONE_AREA` | ثابت |
| `ريلسيد_أنواع_ROUND_HALF_EVEN` | `relseed.types.ROUND_HALF_EVEN` | ثابت |
| `ريلسيد_ستشيما_MAX_ROWS` | `relseed.schema.MAX_ROWS` | ثابت |
| `ريلسيد_كلي_EXIT_FAIL` | `relseed.cli.EXIT_FAIL` | ثابت |
| `ريلسيد_كلي_EXIT_OK` | `relseed.cli.EXIT_OK` | ثابت |
