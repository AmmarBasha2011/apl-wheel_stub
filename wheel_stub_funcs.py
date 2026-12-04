"""مولّد تلقائياً — مكتبة wheel_stub لـ APL.

مكتبة wheel_stub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wheel_stub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHEEL_STUB_FUNCS = {
    "وهيل_ستوب_بويلدابي_بويلد_سديست": "wheel_stub.buildapi.build_sdist",
    "وهيل_ستوب_بويلدابي_بويلد_وهيل": "wheel_stub.buildapi.build_wheel",
    "وهيل_ستوب_خطأ_ريبورت_ينستال_فيلور": "wheel_stub.error.report_install_failure",
    "وهيل_ستوب_خطأ_كودا_فيرسيون_معلومات": "wheel_stub.error.cuda_version_info",
    "وهيل_ستوب_خطأ_ينستال_فيليد_خطأ": "wheel_stub.error.InstallFailedError",
    "وهيل_ستوب_سديست_S_ديست_بويلدير": "wheel_stub.sdist.SDistBuilder",
    "وهيل_ستوب_سديست_S_ديست_بويلدير_اسيرت_فاليد_ميتاداتا": "wheel_stub.sdist.SDistBuilder.assert_valid_metadata",
    "وهيل_ستوب_سديست_S_ديست_بويلدير_بويلد": "wheel_stub.sdist.SDistBuilder.build",
    "وهيل_ستوب_سديست_ريبلاك_ونديرسكور": "wheel_stub.sdist.replace_underscore",
    "وهيل_ستوب_سديست_نورماليز_تارينفو": "wheel_stub.sdist.normalize_tarinfo",
    "وهيل_ستوب_سديست_هل_ستوب_فقط_ماركيد": "wheel_stub.sdist.is_stub_only_marked",
    "وهيل_ستوب_كومون_بارس_ميتاداتا": "wheel_stub.common.parse_metadata",
    "وهيل_ستوب_وهيل_جلب_أساس_دومين": "wheel_stub.wheel.get_base_domain",
    "وهيل_ستوب_وهيل_جلب_إعداد_فروم_بيبروجيكتومل": "wheel_stub.wheel.get_config_from_pyprojecttoml",
    "وهيل_ستوب_وهيل_جلب_كومباتيبل_وهيل": "wheel_stub.wheel.get_compatible_wheel",
    "وهيل_ستوب_وهيل_جلب_ميتاداتا_فروم_بكج_معلومات": "wheel_stub.wheel.get_metadata_from_pkg_info",
    "وهيل_ستوب_وهيل_دونلود_مانوال": "wheel_stub.wheel.download_manual",
    "وهيل_ستوب_وهيل_دونلود_وهيل": "wheel_stub.wheel.download_wheel",
    "وهيل_ستوب_وهيل_هل_كومباتيبل_تاج": "wheel_stub.wheel.is_compatible_tag",
    "وهيل_ستوب_وهيل_ورلوبين_ويث_إعادة_محاولة": "wheel_stub.wheel.urlopen_with_retry",
    "وهيل_ستوب_وهيل_وهيل_صفّي": "wheel_stub.wheel.WheelFilter",
    "وهيل_ستوب_وهيل_وهيل_صفّي_هاندل_ستارتاج": "wheel_stub.wheel.WheelFilter.handle_starttag",
}

WHEEL_STUB_CONSTS = {
    "وهيل_ستوب_خطأ_BASE_DIR": "wheel_stub.error.BASE_DIR",
    "وهيل_ستوب_خطأ_ERROR_تيمبلات": "wheel_stub.error.ERROR_TEMPLATE",
    "وهيل_ستوب_وهيل_WHEEL_STUB_NO_PIP": "wheel_stub.wheel.WHEEL_STUB_NO_PIP",
}

IMPORT_MODULES = ['wheel_stub', 'wheel_stub.buildapi', 'wheel_stub.common', 'wheel_stub.error', 'wheel_stub.sdist', 'wheel_stub.wheel']
IMPORT_CHECK = r"(?<![\w.])(?:wheel_stub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHEEL_STUB_HELP = [
    "# wheel_stub - مكتبة wheel_stub للغة APL",
]

_WHEEL_STUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wheel_stub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHEEL_STUB_CONSTS:
        return WHEEL_STUB_CONSTS[word]
    if word in WHEEL_STUB_FUNCS:
        return WHEEL_STUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHEEL_STUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHEEL_STUB_TOKEN.sub(_wheel_stub_replace, text)
