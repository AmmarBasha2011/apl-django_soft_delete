# مكتبة django_soft_delete للغة APL

مكتبة django_softdelete للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `django_softdelete`.

## التثبيت

```
عمار مكتبة تحميل django_soft_delete
```

أو من داخل مشروعك:

```apl
استورد django_softdelete
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `django_softdelete`، فلازم تكون متسطبة:

```
pip install django-soft-delete
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 31، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دجانجو_سوفتديليت_ابس_دجانجو_سوفت_احذف_إعداد` | `django_softdelete.apps.DjangoSoftDeleteConfig` | دالة |
| `دجانجو_سوفتديليت_ادمين_جلوبال_وبجيكتس_موديل_ادمين` | `django_softdelete.admin.GlobalObjectsModelAdmin` | دالة |
| `دجانجو_سوفتديليت_ادمين_جلوبال_وبجيكتس_موديل_ادمين_جلب_اكتيونس` | `django_softdelete.admin.GlobalObjectsModelAdmin.get_actions` | دالة |
| `دجانجو_سوفتديليت_ادمين_جلوبال_وبجيكتس_موديل_ادمين_جلب_قائمة_صفّي` | `django_softdelete.admin.GlobalObjectsModelAdmin.get_list_filter` | دالة |
| `دجانجو_سوفتديليت_ادمين_جلوبال_وبجيكتس_موديل_ادمين_جلب_كويريسيت` | `django_softdelete.admin.GlobalObjectsModelAdmin.get_queryset` | دالة |
| `دجانجو_سوفتديليت_ادمين_ريستور_سيليكتيد` | `django_softdelete.admin.restore_selected` | دالة |
| `دجانجو_سوفتديليت_ادمين_سوفت_احذف_سيليكتيد` | `django_softdelete.admin.soft_delete_selected` | دالة |
| `دجانجو_سوفتديليت_ادمين_سوفت_ديليتيد_موديل_ادمين` | `django_softdelete.admin.SoftDeletedModelAdmin` | دالة |
| `دجانجو_سوفتديليت_ادمين_سوفت_ديليتيد_موديل_ادمين_جلب_اكتيونس` | `django_softdelete.admin.SoftDeletedModelAdmin.get_actions` | دالة |
| `دجانجو_سوفتديليت_ادمين_سوفت_ديليتيد_موديل_ادمين_جلب_كويريسيت` | `django_softdelete.admin.SoftDeletedModelAdmin.get_queryset` | دالة |
| `دجانجو_سوفتديليت_ادمين_هارد_احذف_سيليكتيد` | `django_softdelete.admin.hard_delete_selected` | دالة |
| `دجانجو_سوفتديليت_فيلتيرس_سوفت_احذف_صفّي` | `django_softdelete.filters.SoftDeleteFilter` | دالة |
| `دجانجو_سوفتديليت_فيلتيرس_سوفت_احذف_صفّي_كويريسيت` | `django_softdelete.filters.SoftDeleteFilter.queryset` | دالة |
| `دجانجو_سوفتديليت_فيلتيرس_سوفت_احذف_صفّي_لوكوبس` | `django_softdelete.filters.SoftDeleteFilter.lookups` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_جلوبال_كويري_ضبط` | `django_softdelete.managers.GlobalQuerySet` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_جلوبال_كويري_ضبط_احذف` | `django_softdelete.managers.GlobalQuerySet.delete` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_جلوبال_كويري_ضبط_ريستور` | `django_softdelete.managers.GlobalQuerySet.restore` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_جلوبال_كويري_ضبط_هارد_احذف` | `django_softdelete.managers.GlobalQuerySet.hard_delete` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_جلوبال_ماناجير` | `django_softdelete.managers.GlobalManager` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_جلوبال_ماناجير_جلب_كويريسيت` | `django_softdelete.managers.GlobalManager.get_queryset` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_ديليتيد_كويري_ضبط` | `django_softdelete.managers.DeletedQuerySet` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_ديليتيد_كويري_ضبط_ريستور` | `django_softdelete.managers.DeletedQuerySet.restore` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_ديليتيد_كويري_ضبط_هارد_احذف` | `django_softdelete.managers.DeletedQuerySet.hard_delete` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_ديليتيد_ماناجير` | `django_softdelete.managers.DeletedManager` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_ديليتيد_ماناجير_جلب_كويريسيت` | `django_softdelete.managers.DeletedManager.get_queryset` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_كويري_ضبط` | `django_softdelete.managers.SoftDeleteQuerySet` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_كويري_ضبط_احذف` | `django_softdelete.managers.SoftDeleteQuerySet.delete` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_كويري_ضبط_هارد_احذف` | `django_softdelete.managers.SoftDeleteQuerySet.hard_delete` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_ماناجير` | `django_softdelete.managers.SoftDeleteManager` | دالة |
| `دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_ماناجير_جلب_كويريسيت` | `django_softdelete.managers.SoftDeleteManager.get_queryset` | دالة |
| `دجانجو_سوفتديليت_يكسيبتيونس_سوفت_احذف_استثناء` | `django_softdelete.exceptions.SoftDeleteException` | دالة |
| `دجانجو_سوفتديليت_ادمين_ريجولار_احذف_اكتيون_NAME` | `django_softdelete.admin.REGULAR_DELETE_ACTION_NAME` | ثابت |
