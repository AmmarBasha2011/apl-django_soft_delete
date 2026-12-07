"""مولّد تلقائياً — مكتبة django_soft_delete لـ APL.

مكتبة django_softdelete للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_softdelete، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SOFT_DELETE_FUNCS = {
    "دجانجو_سوفتديليت_ابس_دجانجو_سوفت_احذف_إعداد": "django_softdelete.apps.DjangoSoftDeleteConfig",
    "دجانجو_سوفتديليت_ادمين_جلوبال_وبجيكتس_موديل_ادمين": "django_softdelete.admin.GlobalObjectsModelAdmin",
    "دجانجو_سوفتديليت_ادمين_جلوبال_وبجيكتس_موديل_ادمين_جلب_اكتيونس": "django_softdelete.admin.GlobalObjectsModelAdmin.get_actions",
    "دجانجو_سوفتديليت_ادمين_جلوبال_وبجيكتس_موديل_ادمين_جلب_قائمة_صفّي": "django_softdelete.admin.GlobalObjectsModelAdmin.get_list_filter",
    "دجانجو_سوفتديليت_ادمين_جلوبال_وبجيكتس_موديل_ادمين_جلب_كويريسيت": "django_softdelete.admin.GlobalObjectsModelAdmin.get_queryset",
    "دجانجو_سوفتديليت_ادمين_ريستور_سيليكتيد": "django_softdelete.admin.restore_selected",
    "دجانجو_سوفتديليت_ادمين_سوفت_احذف_سيليكتيد": "django_softdelete.admin.soft_delete_selected",
    "دجانجو_سوفتديليت_ادمين_سوفت_ديليتيد_موديل_ادمين": "django_softdelete.admin.SoftDeletedModelAdmin",
    "دجانجو_سوفتديليت_ادمين_سوفت_ديليتيد_موديل_ادمين_جلب_اكتيونس": "django_softdelete.admin.SoftDeletedModelAdmin.get_actions",
    "دجانجو_سوفتديليت_ادمين_سوفت_ديليتيد_موديل_ادمين_جلب_كويريسيت": "django_softdelete.admin.SoftDeletedModelAdmin.get_queryset",
    "دجانجو_سوفتديليت_ادمين_هارد_احذف_سيليكتيد": "django_softdelete.admin.hard_delete_selected",
    "دجانجو_سوفتديليت_فيلتيرس_سوفت_احذف_صفّي": "django_softdelete.filters.SoftDeleteFilter",
    "دجانجو_سوفتديليت_فيلتيرس_سوفت_احذف_صفّي_كويريسيت": "django_softdelete.filters.SoftDeleteFilter.queryset",
    "دجانجو_سوفتديليت_فيلتيرس_سوفت_احذف_صفّي_لوكوبس": "django_softdelete.filters.SoftDeleteFilter.lookups",
    "دجانجو_سوفتديليت_ماناجيرس_جلوبال_كويري_ضبط": "django_softdelete.managers.GlobalQuerySet",
    "دجانجو_سوفتديليت_ماناجيرس_جلوبال_كويري_ضبط_احذف": "django_softdelete.managers.GlobalQuerySet.delete",
    "دجانجو_سوفتديليت_ماناجيرس_جلوبال_كويري_ضبط_ريستور": "django_softdelete.managers.GlobalQuerySet.restore",
    "دجانجو_سوفتديليت_ماناجيرس_جلوبال_كويري_ضبط_هارد_احذف": "django_softdelete.managers.GlobalQuerySet.hard_delete",
    "دجانجو_سوفتديليت_ماناجيرس_جلوبال_ماناجير": "django_softdelete.managers.GlobalManager",
    "دجانجو_سوفتديليت_ماناجيرس_جلوبال_ماناجير_جلب_كويريسيت": "django_softdelete.managers.GlobalManager.get_queryset",
    "دجانجو_سوفتديليت_ماناجيرس_ديليتيد_كويري_ضبط": "django_softdelete.managers.DeletedQuerySet",
    "دجانجو_سوفتديليت_ماناجيرس_ديليتيد_كويري_ضبط_ريستور": "django_softdelete.managers.DeletedQuerySet.restore",
    "دجانجو_سوفتديليت_ماناجيرس_ديليتيد_كويري_ضبط_هارد_احذف": "django_softdelete.managers.DeletedQuerySet.hard_delete",
    "دجانجو_سوفتديليت_ماناجيرس_ديليتيد_ماناجير": "django_softdelete.managers.DeletedManager",
    "دجانجو_سوفتديليت_ماناجيرس_ديليتيد_ماناجير_جلب_كويريسيت": "django_softdelete.managers.DeletedManager.get_queryset",
    "دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_كويري_ضبط": "django_softdelete.managers.SoftDeleteQuerySet",
    "دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_كويري_ضبط_احذف": "django_softdelete.managers.SoftDeleteQuerySet.delete",
    "دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_كويري_ضبط_هارد_احذف": "django_softdelete.managers.SoftDeleteQuerySet.hard_delete",
    "دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_ماناجير": "django_softdelete.managers.SoftDeleteManager",
    "دجانجو_سوفتديليت_ماناجيرس_سوفت_احذف_ماناجير_جلب_كويريسيت": "django_softdelete.managers.SoftDeleteManager.get_queryset",
    "دجانجو_سوفتديليت_يكسيبتيونس_سوفت_احذف_استثناء": "django_softdelete.exceptions.SoftDeleteException",
}

DJANGO_SOFT_DELETE_CONSTS = {
    "دجانجو_سوفتديليت_ادمين_ريجولار_احذف_اكتيون_NAME": "django_softdelete.admin.REGULAR_DELETE_ACTION_NAME",
}

IMPORT_MODULES = ['django_softdelete', 'django_softdelete.admin', 'django_softdelete.apps', 'django_softdelete.exceptions', 'django_softdelete.filters', 'django_softdelete.managers']
IMPORT_CHECK = r"(?<![\w.])(?:django_softdelete)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SOFT_DELETE_HELP = [
    "# django_soft_delete - مكتبة django_softdelete للغة APL",
]

_DJANGO_SOFT_DELETE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_soft_delete_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SOFT_DELETE_CONSTS:
        return DJANGO_SOFT_DELETE_CONSTS[word]
    if word in DJANGO_SOFT_DELETE_FUNCS:
        return DJANGO_SOFT_DELETE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SOFT_DELETE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SOFT_DELETE_TOKEN.sub(_django_soft_delete_replace, text)
