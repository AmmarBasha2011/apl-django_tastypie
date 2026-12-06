"""مولّد تلقائياً — مكتبة django_tastypie لـ APL.

مكتبة tastypie للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tastypie، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_TASTYPIE_FUNCS = {
    "تاستيبي_بوندل_بوندل": "tastypie.bundle.Bundle",
    "تاستيبي_ثروتل_أساس_ثروتل": "tastypie.throttle.BaseThrottle",
    "تاستيبي_ثروتل_أساس_ثروتل_اكسيسيد": "tastypie.throttle.BaseThrottle.accessed",
    "تاستيبي_ثروتل_أساس_ثروتل_شاولد_بي_ثروتليد": "tastypie.throttle.BaseThrottle.should_be_throttled",
    "تاستيبي_ثروتل_أساس_ثروتل_كونفيرت_يدينتيفير_إلى_مفتاح": "tastypie.throttle.BaseThrottle.convert_identifier_to_key",
    "تاستيبي_ثروتل_ذاكرة_مؤقتة_DB_ثروتل": "tastypie.throttle.CacheDBThrottle",
    "تاستيبي_ثروتل_ذاكرة_مؤقتة_DB_ثروتل_اكسيسيد": "tastypie.throttle.CacheDBThrottle.accessed",
    "تاستيبي_ثروتل_ذاكرة_مؤقتة_ثروتل": "tastypie.throttle.CacheThrottle",
    "تاستيبي_ثروتل_ذاكرة_مؤقتة_ثروتل_اكسيسيد": "tastypie.throttle.CacheThrottle.accessed",
    "تاستيبي_ثروتل_ذاكرة_مؤقتة_ثروتل_شاولد_بي_ثروتليد": "tastypie.throttle.CacheThrottle.should_be_throttled",
    "تاستيبي_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة": "tastypie.cache.SimpleCache",
    "تاستيبي_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة_جلب": "tastypie.cache.SimpleCache.get",
    "تاستيبي_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كونترول": "tastypie.cache.SimpleCache.cache_control",
    "تاستيبي_ذاكرة_مؤقتة_سيمبل_ذاكرة_مؤقتة_ضبط": "tastypie.cache.SimpleCache.set",
    "تاستيبي_ذاكرة_مؤقتة_نو_ذاكرة_مؤقتة": "tastypie.cache.NoCache",
    "تاستيبي_ذاكرة_مؤقتة_نو_ذاكرة_مؤقتة_جلب": "tastypie.cache.NoCache.get",
    "تاستيبي_ذاكرة_مؤقتة_نو_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كونترول": "tastypie.cache.NoCache.cache_control",
    "تاستيبي_ذاكرة_مؤقتة_نو_ذاكرة_مؤقتة_ضبط": "tastypie.cache.NoCache.set",
    "تاستيبي_ذاكرة_مؤقتة_نو_ذاكرة_مؤقتة_كاتشيبل": "tastypie.cache.NoCache.cacheable",
    "تاستيبي_فاليداتيون_فاليداتيون": "tastypie.validation.Validation",
    "تاستيبي_فاليداتيون_فاليداتيون_هل_فاليد": "tastypie.validation.Validation.is_valid",
    "تاستيبي_فاليداتيون_فورم_فاليداتيون": "tastypie.validation.FormValidation",
    "تاستيبي_فاليداتيون_فورم_فاليداتيون_فورم_ارجس": "tastypie.validation.FormValidation.form_args",
    "تاستيبي_فاليداتيون_فورم_فاليداتيون_هل_فاليد": "tastypie.validation.FormValidation.is_valid",
    "تاستيبي_فاليداتيون_كلينيد_بيانات_فورم_فاليداتيون": "tastypie.validation.CleanedDataFormValidation",
    "تاستيبي_فاليداتيون_كلينيد_بيانات_فورم_فاليداتيون_هل_فاليد": "tastypie.validation.CleanedDataFormValidation.is_valid",
    "تاستيبي_ميجراتيونس_0002_ابي_اكسيس_ورل_طول_ميجراتيون": "tastypie.migrations.0002_api_access_url_length.Migration",
    "تاستيبي_هتب_هتب_ابليكاتيون_خطأ": "tastypie.http.HttpApplicationError",
    "تاستيبي_هتب_هتب_اكسيبتيد": "tastypie.http.HttpAccepted",
    "تاستيبي_هتب_هتب_باد_ريكويست": "tastypie.http.HttpBadRequest",
    "تاستيبي_هتب_هتب_تو_كثير_ريكويستس": "tastypie.http.HttpTooManyRequests",
    "تاستيبي_هتب_هتب_جون": "tastypie.http.HttpGone",
    "تاستيبي_هتب_هتب_سي_وثير": "tastypie.http.HttpSeeOther",
    "تاستيبي_هتب_هتب_فوربيدين": "tastypie.http.HttpForbidden",
    "تاستيبي_هتب_هتب_كريتيد": "tastypie.http.HttpCreated",
    "تاستيبي_هتب_هتب_كونفليكت": "tastypie.http.HttpConflict",
    "تاستيبي_هتب_هتب_مولتيبل_تشويسيس": "tastypie.http.HttpMultipleChoices",
    "تاستيبي_هتب_هتب_ميثود_نوت_الويد": "tastypie.http.HttpMethodNotAllowed",
    "تاستيبي_هتب_هتب_نو_كونتينت": "tastypie.http.HttpNoContent",
    "تاستيبي_هتب_هتب_نوت_اكسيبتابل": "tastypie.http.HttpNotAcceptable",
    "تاستيبي_هتب_هتب_نوت_فاوند": "tastypie.http.HttpNotFound",
    "تاستيبي_هتب_هتب_نوت_موديفيد": "tastypie.http.HttpNotModified",
    "تاستيبي_هتب_هتب_نوت_يمبليمينتيد": "tastypie.http.HttpNotImplemented",
    "تاستيبي_هتب_هتب_وناوثوريزيد": "tastypie.http.HttpUnauthorized",
    "تاستيبي_هتب_هتب_ونبروسيسابل_ينتيتي": "tastypie.http.HttpUnprocessableEntity",
    "تاستيبي_هتب_هتب_ونسوبورتيد_ميديا_نوع": "tastypie.http.HttpUnsupportedMediaType",
}

DJANGO_TASTYPIE_CONSTS = {
    "تاستيبي_كونستانتس_ALL": "tastypie.constants.ALL",
    "تاستيبي_كونستانتس_ALL_WITH_ريلاتيونس": "tastypie.constants.ALL_WITH_RELATIONS",
}

IMPORT_MODULES = ['tastypie', 'tastypie.bundle', 'tastypie.cache', 'tastypie.constants', 'tastypie.http', 'tastypie.migrations.0002_api_access_url_length', 'tastypie.throttle', 'tastypie.validation']
IMPORT_CHECK = r"(?<![\w.])(?:tastypie)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_TASTYPIE_HELP = [
    "# django_tastypie - مكتبة tastypie للغة APL",
]

_DJANGO_TASTYPIE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_tastypie_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_TASTYPIE_CONSTS:
        return DJANGO_TASTYPIE_CONSTS[word]
    if word in DJANGO_TASTYPIE_FUNCS:
        return DJANGO_TASTYPIE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_TASTYPIE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_TASTYPIE_TOKEN.sub(_django_tastypie_replace, text)
