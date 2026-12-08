"""مولّد تلقائياً — مكتبة sklearn_freezer لـ APL.

مكتبة sklearn_freezer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sklearn_freezer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SKLEARN_FREEZER_FUNCS = {
    "سكليرن_فريزير_باكيند_باكيند_كومبيلير": "sklearn_freezer.backend.BackendCompiler",
    "سكليرن_فريزير_باكيند_بيثون_كومبيلير_افتراضي_غلاف": "sklearn_freezer.backend.python_compiler.default_wrapper",
    "سكليرن_فريزير_باكيند_بيثون_كومبيلير_باتش_غلاف_نومبي": "sklearn_freezer.backend.python_compiler.batch_wrapper_numpy",
    "سكليرن_فريزير_باكيند_جلب_تضمين_ديرس": "sklearn_freezer.backend.get_include_dirs",
    "سكليرن_فريزير_باكيند_جلب_كومبيلير": "sklearn_freezer.backend.get_compiler",
    "سكليرن_فريزير_باكيند_جلب_يكسترا_كومبيل_ارجس": "sklearn_freezer.backend.get_extra_compile_args",
    "سكليرن_فريزير_باكيند_جلب_يكسترا_لينك_ارجس": "sklearn_freezer.backend.get_extra_link_args",
    "سكليرن_فريزير_باكيند_جلب_يكستينسيون": "sklearn_freezer.backend.get_extension",
    "سكليرن_فريزير_باكيند_سيثون_كومبيلير_افتراضي_غلاف": "sklearn_freezer.backend.cython_compiler.default_wrapper",
    "سكليرن_فريزير_باكيند_سيثون_كومبيلير_باتش_غلاف_نومبي": "sklearn_freezer.backend.cython_compiler.batch_wrapper_numpy",
    "سكليرن_فريزير_باكيند_ك_كومبيلير_افتراضي_غلاف": "sklearn_freezer.backend.c_compiler.default_wrapper",
    "سكليرن_فريزير_باكيند_ك_كومبيلير_باتش_غلاف_نومبي": "sklearn_freezer.backend.c_compiler.batch_wrapper_numpy",
    "سكليرن_فريزير_باكيند_كور_كود_غلاف": "sklearn_freezer.backend.core.CodeWrapper",
    "سكليرن_فريزير_باكيند_كور_كومبيل_فونكتيون": "sklearn_freezer.backend.core.compile_function",
    "سكليرن_فريزير_باكيند_كور_كومبيل_مودول": "sklearn_freezer.backend.core.compile_module",
    "سكليرن_فريزير_باكيند_وتيلس_جلب_ن_ارجس_فروم_كود": "sklearn_freezer.backend.utils.get_n_args_from_code",
    "سكليرن_فريزير_باكيند_وتيلس_سيلينت_سيتوب": "sklearn_freezer.backend.utils.silent_setup",
    "سكليرن_فريزير_باكيند_وتيلس_قسّم_مسار": "sklearn_freezer.backend.utils.split_path",
    "سكليرن_فريزير_باكيند_وتيلس_يمبورت_مودول_فروم_دير": "sklearn_freezer.backend.utils.import_module_from_dir",
    "سكليرن_فريزير_كوديجين_جلب_كوديجين": "sklearn_freezer.codegen.get_codegen",
    "سكليرن_فريزير_كوديجين_جلب_يمبل": "sklearn_freezer.codegen.get_impl",
    "سكليرن_فريزير_كوديجين_ديسيسيون_تري_كلاسيفير_تري_إلى_كود": "sklearn_freezer.codegen.decision_tree_classifier.tree_to_code",
    "سكليرن_فريزير_كوديجين_ديسيسيون_تري_كلاسيفير_جينيرات_بريديكت_بروبا_بيثون": "sklearn_freezer.codegen.decision_tree_classifier.generate_predict_proba_python",
    "سكليرن_فريزير_كوديجين_ديسيسيون_تري_كلاسيفير_جينيرات_بريديكت_بروبا_سيثون": "sklearn_freezer.codegen.decision_tree_classifier.generate_predict_proba_cython",
    "سكليرن_فريزير_كوديجين_ديسيسيون_تري_كلاسيفير_جينيرات_بريديكت_بروبا_ك": "sklearn_freezer.codegen.decision_tree_classifier.generate_predict_proba_c",
    "سكليرن_فريزير_كوديجين_فوريست_كلاسيفير_جينيرات_بريديكت_بروبا_بيثون": "sklearn_freezer.codegen.forest_classifier.generate_predict_proba_python",
    "سكليرن_فريزير_كوديجين_فوريست_كلاسيفير_جينيرات_بريديكت_بروبا_سيثون": "sklearn_freezer.codegen.forest_classifier.generate_predict_proba_cython",
    "سكليرن_فريزير_كوديجين_فوريست_كلاسيفير_جينيرات_بريديكت_بروبا_ك": "sklearn_freezer.codegen.forest_classifier.generate_predict_proba_c",
    "سكليرن_فريزير_كوديجين_كود_جين": "sklearn_freezer.codegen.CodeGen",
    "سكليرن_فريزير_كومبيل": "sklearn_freezer.compile",
}

SKLEARN_FREEZER_CONSTS = {
    "سكليرن_فريزير_باكيند_بيثون_كومبيلير_NUMPY_BATCH_فونكتيون_تيمبلات": "sklearn_freezer.backend.python_compiler.NUMPY_BATCH_FUNCTION_TEMPLATE",
    "سكليرن_فريزير_باكيند_سيثون_كومبيلير_NUMPY_BATCH_فونكتيون_تيمبلات": "sklearn_freezer.backend.cython_compiler.NUMPY_BATCH_FUNCTION_TEMPLATE",
    "سكليرن_فريزير_باكيند_سيثون_كومبيلير_سيثون_بريمبل": "sklearn_freezer.backend.cython_compiler.CYTHON_PREAMBLE",
    "سكليرن_فريزير_باكيند_ك_كومبيلير_C_بريمبل": "sklearn_freezer.backend.c_compiler.C_PREAMBLE",
    "سكليرن_فريزير_باكيند_ك_كومبيلير_NUMPY_BATCH_فونكتيون_تيمبلات": "sklearn_freezer.backend.c_compiler.NUMPY_BATCH_FUNCTION_TEMPLATE",
    "سكليرن_فريزير_باكيند_ك_كومبيلير_افتراضي_فونكتيون_تيمبلات": "sklearn_freezer.backend.c_compiler.DEFAULT_FUNCTION_TEMPLATE",
}

IMPORT_MODULES = ['sklearn_freezer', 'sklearn_freezer.backend', 'sklearn_freezer.backend.c_compiler', 'sklearn_freezer.backend.core', 'sklearn_freezer.backend.cython_compiler', 'sklearn_freezer.backend.python_compiler', 'sklearn_freezer.backend.utils', 'sklearn_freezer.codegen', 'sklearn_freezer.codegen.decision_tree_classifier', 'sklearn_freezer.codegen.forest_classifier']
IMPORT_CHECK = r"(?<![\w.])(?:sklearn_freezer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SKLEARN_FREEZER_HELP = [
    "# sklearn_freezer - مكتبة sklearn_freezer للغة APL",
]

_SKLEARN_FREEZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sklearn_freezer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SKLEARN_FREEZER_CONSTS:
        return SKLEARN_FREEZER_CONSTS[word]
    if word in SKLEARN_FREEZER_FUNCS:
        return SKLEARN_FREEZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SKLEARN_FREEZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SKLEARN_FREEZER_TOKEN.sub(_sklearn_freezer_replace, text)
