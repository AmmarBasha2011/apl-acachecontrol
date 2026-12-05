"""مولّد تلقائياً — مكتبة acachecontrol لـ APL.

مكتبة acachecontrol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acachecontrol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACACHECONTROL_FUNCS = {
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول": "acachecontrol.acachecontrol.AsyncCacheControl",
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول_احذف": "acachecontrol.acachecontrol.AsyncCacheControl.delete",
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول_امسح_ذاكرة_مؤقتة": "acachecontrol.acachecontrol.AsyncCacheControl.clear_cache",
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول_باتش": "acachecontrol.acachecontrol.AsyncCacheControl.patch",
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول_بوت": "acachecontrol.acachecontrol.AsyncCacheControl.put",
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول_بوست": "acachecontrol.acachecontrol.AsyncCacheControl.post",
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول_جلب": "acachecontrol.acachecontrol.AsyncCacheControl.get",
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول_رأس": "acachecontrol.acachecontrol.AsyncCacheControl.head",
    "اكاتشيكونترول_اكاتشيكونترول_اسينك_ذاكرة_مؤقتة_كونترول_ريكويست": "acachecontrol.acachecontrol.AsyncCacheControl.request",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة": "acachecontrol.cache.AsyncCache",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_أضف": "acachecontrol.cache.AsyncCache.add",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_احذف": "acachecontrol.cache.AsyncCache.delete",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة": "acachecontrol.cache.AsyncCache.clear_cache",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_بارس_ذاكرة_مؤقتة_كونترول_هيدير": "acachecontrol.cache.AsyncCache.parse_cache_control_header",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_جلب": "acachecontrol.cache.AsyncCache.get",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_ريجيستير_جديد_مفتاح": "acachecontrol.cache.AsyncCache.register_new_key",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_ريليس_جديد_مفتاح": "acachecontrol.cache.AsyncCache.release_new_key",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_هل_ذاكرة_مؤقتة_ينتري_منتهي": "acachecontrol.cache.AsyncCache.is_cache_entry_expired",
    "اكاتشيكونترول_ذاكرة_مؤقتة_اسينك_ذاكرة_مؤقتة_يملك_فاليد_ينتري": "acachecontrol.cache.AsyncCache.has_valid_entry",
    "اكاتشيكونترول_ريكويست_كونتيكست_ماناجير_ريكويست_كونتيكست_ماناجير": "acachecontrol.request_context_manager.RequestContextManager",
    "اكاتشيكونترول_ريكويست_كونتيكست_ماناجير_ريكويست_كونتيكست_ماناجير_جسون": "acachecontrol.request_context_manager.RequestContextManager.json",
    "اكاتشيكونترول_ريكويست_كونتيكست_ماناجير_ريكويست_كونتيكست_ماناجير_نص": "acachecontrol.request_context_manager.RequestContextManager.text",
    "اكاتشيكونترول_يكسيبتيونس_أساس_A_ذاكرة_مؤقتة_كونترول_استثناء": "acachecontrol.exceptions.BaseACacheControlException",
    "اكاتشيكونترول_يكسيبتيونس_ذاكرة_مؤقتة_استثناء": "acachecontrol.exceptions.CacheException",
    "اكاتشيكونترول_يكسيبتيونس_مهلة_استثناء": "acachecontrol.exceptions.TimeoutException",
}

ACACHECONTROL_CONSTS = {
    "اكاتشيكونترول_ذاكرة_مؤقتة_افتراضي_CACHE_كاباسيتي": "acachecontrol.cache.DEFAULT_CACHE_CAPACITY",
    "اكاتشيكونترول_ذاكرة_مؤقتة_افتراضي_MAX_AGE": "acachecontrol.cache.DEFAULT_MAX_AGE",
    "اكاتشيكونترول_ذاكرة_مؤقتة_افتراضي_SLEEP_TIME": "acachecontrol.cache.DEFAULT_SLEEP_TIME",
    "اكاتشيكونترول_ذاكرة_مؤقتة_افتراضي_WAIT_مهلة": "acachecontrol.cache.DEFAULT_WAIT_TIMEOUT",
    "اكاتشيكونترول_ريكويست_كونتيكست_ماناجير_افتراضي_WAIT_مهلة": "acachecontrol.request_context_manager.DEFAULT_WAIT_TIMEOUT",
    "اكاتشيكونترول_كونستانتس_افتراضي_CACHE_كاباسيتي": "acachecontrol.constants.DEFAULT_CACHE_CAPACITY",
    "اكاتشيكونترول_كونستانتس_افتراضي_MAX_AGE": "acachecontrol.constants.DEFAULT_MAX_AGE",
    "اكاتشيكونترول_كونستانتس_افتراضي_SLEEP_TIME": "acachecontrol.constants.DEFAULT_SLEEP_TIME",
    "اكاتشيكونترول_كونستانتس_افتراضي_WAIT_مهلة": "acachecontrol.constants.DEFAULT_WAIT_TIMEOUT",
}

IMPORT_MODULES = ['acachecontrol', 'acachecontrol.acachecontrol', 'acachecontrol.cache', 'acachecontrol.constants', 'acachecontrol.exceptions', 'acachecontrol.request_context_manager']
IMPORT_CHECK = r"(?<![\w.])(?:acachecontrol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACACHECONTROL_HELP = [
    "# acachecontrol - مكتبة acachecontrol للغة APL",
]

_ACACHECONTROL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acachecontrol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACACHECONTROL_CONSTS:
        return ACACHECONTROL_CONSTS[word]
    if word in ACACHECONTROL_FUNCS:
        return ACACHECONTROL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACACHECONTROL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACACHECONTROL_TOKEN.sub(_acachecontrol_replace, text)
