# مكتبة sklearn_freezer للغة APL

مكتبة sklearn_freezer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sklearn_freezer`.

## التثبيت

```
عمار مكتبة تحميل sklearn_freezer
```

أو من داخل مشروعك:

```apl
استورد sklearn_freezer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sklearn_freezer`، فلازم تكون متسطبة:

```
pip install sklearn_freezer
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 30، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكليرن_فريزير_باكيند_باكيند_كومبيلير` | `sklearn_freezer.backend.BackendCompiler` | دالة |
| `سكليرن_فريزير_باكيند_بيثون_كومبيلير_افتراضي_غلاف` | `sklearn_freezer.backend.python_compiler.default_wrapper` | دالة |
| `سكليرن_فريزير_باكيند_بيثون_كومبيلير_باتش_غلاف_نومبي` | `sklearn_freezer.backend.python_compiler.batch_wrapper_numpy` | دالة |
| `سكليرن_فريزير_باكيند_جلب_تضمين_ديرس` | `sklearn_freezer.backend.get_include_dirs` | دالة |
| `سكليرن_فريزير_باكيند_جلب_كومبيلير` | `sklearn_freezer.backend.get_compiler` | دالة |
| `سكليرن_فريزير_باكيند_جلب_يكسترا_كومبيل_ارجس` | `sklearn_freezer.backend.get_extra_compile_args` | دالة |
| `سكليرن_فريزير_باكيند_جلب_يكسترا_لينك_ارجس` | `sklearn_freezer.backend.get_extra_link_args` | دالة |
| `سكليرن_فريزير_باكيند_جلب_يكستينسيون` | `sklearn_freezer.backend.get_extension` | دالة |
| `سكليرن_فريزير_باكيند_سيثون_كومبيلير_افتراضي_غلاف` | `sklearn_freezer.backend.cython_compiler.default_wrapper` | دالة |
| `سكليرن_فريزير_باكيند_سيثون_كومبيلير_باتش_غلاف_نومبي` | `sklearn_freezer.backend.cython_compiler.batch_wrapper_numpy` | دالة |
| `سكليرن_فريزير_باكيند_ك_كومبيلير_افتراضي_غلاف` | `sklearn_freezer.backend.c_compiler.default_wrapper` | دالة |
| `سكليرن_فريزير_باكيند_ك_كومبيلير_باتش_غلاف_نومبي` | `sklearn_freezer.backend.c_compiler.batch_wrapper_numpy` | دالة |
| `سكليرن_فريزير_باكيند_كور_كود_غلاف` | `sklearn_freezer.backend.core.CodeWrapper` | دالة |
| `سكليرن_فريزير_باكيند_كور_كومبيل_فونكتيون` | `sklearn_freezer.backend.core.compile_function` | دالة |
| `سكليرن_فريزير_باكيند_كور_كومبيل_مودول` | `sklearn_freezer.backend.core.compile_module` | دالة |
| `سكليرن_فريزير_باكيند_وتيلس_جلب_ن_ارجس_فروم_كود` | `sklearn_freezer.backend.utils.get_n_args_from_code` | دالة |
| `سكليرن_فريزير_باكيند_وتيلس_سيلينت_سيتوب` | `sklearn_freezer.backend.utils.silent_setup` | دالة |
| `سكليرن_فريزير_باكيند_وتيلس_قسّم_مسار` | `sklearn_freezer.backend.utils.split_path` | دالة |
| `سكليرن_فريزير_باكيند_وتيلس_يمبورت_مودول_فروم_دير` | `sklearn_freezer.backend.utils.import_module_from_dir` | دالة |
| `سكليرن_فريزير_كوديجين_جلب_كوديجين` | `sklearn_freezer.codegen.get_codegen` | دالة |
| `سكليرن_فريزير_كوديجين_جلب_يمبل` | `sklearn_freezer.codegen.get_impl` | دالة |
| `سكليرن_فريزير_كوديجين_ديسيسيون_تري_كلاسيفير_تري_إلى_كود` | `sklearn_freezer.codegen.decision_tree_classifier.tree_to_code` | دالة |
| `سكليرن_فريزير_كوديجين_ديسيسيون_تري_كلاسيفير_جينيرات_بريديكت_بروبا_بيثون` | `sklearn_freezer.codegen.decision_tree_classifier.generate_predict_proba_python` | دالة |
| `سكليرن_فريزير_كوديجين_ديسيسيون_تري_كلاسيفير_جينيرات_بريديكت_بروبا_سيثون` | `sklearn_freezer.codegen.decision_tree_classifier.generate_predict_proba_cython` | دالة |
| `سكليرن_فريزير_كوديجين_ديسيسيون_تري_كلاسيفير_جينيرات_بريديكت_بروبا_ك` | `sklearn_freezer.codegen.decision_tree_classifier.generate_predict_proba_c` | دالة |
| `سكليرن_فريزير_كوديجين_فوريست_كلاسيفير_جينيرات_بريديكت_بروبا_بيثون` | `sklearn_freezer.codegen.forest_classifier.generate_predict_proba_python` | دالة |
| `سكليرن_فريزير_كوديجين_فوريست_كلاسيفير_جينيرات_بريديكت_بروبا_سيثون` | `sklearn_freezer.codegen.forest_classifier.generate_predict_proba_cython` | دالة |
| `سكليرن_فريزير_كوديجين_فوريست_كلاسيفير_جينيرات_بريديكت_بروبا_ك` | `sklearn_freezer.codegen.forest_classifier.generate_predict_proba_c` | دالة |
| `سكليرن_فريزير_كوديجين_كود_جين` | `sklearn_freezer.codegen.CodeGen` | دالة |
| `سكليرن_فريزير_كومبيل` | `sklearn_freezer.compile` | دالة |
| `سكليرن_فريزير_باكيند_بيثون_كومبيلير_NUMPY_BATCH_فونكتيون_تيمبلات` | `sklearn_freezer.backend.python_compiler.NUMPY_BATCH_FUNCTION_TEMPLATE` | ثابت |
| `سكليرن_فريزير_باكيند_سيثون_كومبيلير_NUMPY_BATCH_فونكتيون_تيمبلات` | `sklearn_freezer.backend.cython_compiler.NUMPY_BATCH_FUNCTION_TEMPLATE` | ثابت |
| `سكليرن_فريزير_باكيند_سيثون_كومبيلير_سيثون_بريمبل` | `sklearn_freezer.backend.cython_compiler.CYTHON_PREAMBLE` | ثابت |
| `سكليرن_فريزير_باكيند_ك_كومبيلير_C_بريمبل` | `sklearn_freezer.backend.c_compiler.C_PREAMBLE` | ثابت |
| `سكليرن_فريزير_باكيند_ك_كومبيلير_NUMPY_BATCH_فونكتيون_تيمبلات` | `sklearn_freezer.backend.c_compiler.NUMPY_BATCH_FUNCTION_TEMPLATE` | ثابت |
| `سكليرن_فريزير_باكيند_ك_كومبيلير_افتراضي_فونكتيون_تيمبلات` | `sklearn_freezer.backend.c_compiler.DEFAULT_FUNCTION_TEMPLATE` | ثابت |
