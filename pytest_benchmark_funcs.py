"""مولّد تلقائياً — مكتبة pytest_benchmark لـ APL.

قياس الأداء داخل pytest.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_benchmark، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_BENCHMARK_FUNCS = {
    "بايتست_بنشمارك_إحصاءات_إحصاءات": "pytest_benchmark.stats.Stats",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_أدنى": "pytest_benchmark.stats.Stats.min",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_أقصى": "pytest_benchmark.stats.Stats.max",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_إجمالي": "pytest_benchmark.stats.Stats.total",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_اس_قاموس": "pytest_benchmark.stats.Stats.as_dict",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_اوتليرس": "pytest_benchmark.stats.Stats.outliers",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_حدّث": "pytest_benchmark.stats.Stats.update",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_راوندس": "pytest_benchmark.stats.Stats.rounds",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_ستديف": "pytest_benchmark.stats.Stats.stddev",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_ق_1": "pytest_benchmark.stats.Stats.q1",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_ق_3": "pytest_benchmark.stats.Stats.q3",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_لد_15_يقر": "pytest_benchmark.stats.Stats.ld15iqr",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_متوسط": "pytest_benchmark.stats.Stats.mean",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_مرتب_بيانات": "pytest_benchmark.stats.Stats.sorted_data",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_هد_15_يقر": "pytest_benchmark.stats.Stats.hd15iqr",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_وبس": "pytest_benchmark.stats.Stats.ops",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_وسيط": "pytest_benchmark.stats.Stats.median",
    "بايتست_بنشمارك_إحصاءات_إحصاءات_يقر": "pytest_benchmark.stats.Stats.iqr",
    "بايتست_بنشمارك_إحصاءات_ميتاداتا": "pytest_benchmark.stats.Metadata",
    "بايتست_بنشمارك_إحصاءات_ميتاداتا_اس_قاموس": "pytest_benchmark.stats.Metadata.as_dict",
    "بايتست_بنشمارك_إحصاءات_ميتاداتا_جلب": "pytest_benchmark.stats.Metadata.get",
    "بايتست_بنشمارك_إحصاءات_ميتاداتا_حدّث": "pytest_benchmark.stats.Metadata.update",
    "بايتست_بنشمارك_إحصاءات_نورماليز_إحصاءات": "pytest_benchmark.stats.normalize_stats",
    "بايتست_بنشمارك_بلوجين_أضف_جلوبال_خيارات": "pytest_benchmark.plugin.add_global_options",
    "بايتست_بنشمارك_بلوجين_أضف_ديسبلي_خيارات": "pytest_benchmark.plugin.add_display_options",
    "بايتست_بنشمارك_بلوجين_أضف_كسف_خيارات": "pytest_benchmark.plugin.add_csv_options",
    "بايتست_بنشمارك_بلوجين_أضف_هيستوجرام_خيارات": "pytest_benchmark.plugin.add_histogram_options",
    "بايتست_بنشمارك_بلوجين_بيتيست_ادهوكس": "pytest_benchmark.plugin.pytest_addhooks",
    "بايتست_بنشمارك_بلوجين_بيتيست_ادوبتيون": "pytest_benchmark.plugin.pytest_addoption",
    "بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_جمّع_إحصاءات": "pytest_benchmark.plugin.pytest_benchmark_group_stats",
    "بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_جينيرات_جسون": "pytest_benchmark.plugin.pytest_benchmark_generate_json",
    "بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_جينيرات_كوميت_معلومات": "pytest_benchmark.plugin.pytest_benchmark_generate_commit_info",
    "بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_جينيرات_ماتشين_معلومات": "pytest_benchmark.plugin.pytest_benchmark_generate_machine_info",
    "بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_سكال_ونيت": "pytest_benchmark.plugin.pytest_benchmark_scale_unit",
    "بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_كومبار_ماتشين_معلومات": "pytest_benchmark.plugin.pytest_benchmark_compare_machine_info",
    "بايتست_بنشمارك_بلوجين_بيتيست_تيرمينال_سوماري": "pytest_benchmark.plugin.pytest_terminal_summary",
    "بايتست_بنشمارك_بلوجين_بيتيست_رونتيست_سيتوب": "pytest_benchmark.plugin.pytest_runtest_setup",
    "بايتست_بنشمارك_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_benchmark.plugin.pytest_runtest_makereport",
    "بايتست_بنشمارك_بلوجين_بيتيست_ريبورت_هيدير": "pytest_benchmark.plugin.pytest_report_header",
    "بايتست_بنشمارك_بلوجين_بيتيست_سيسيونفينيش": "pytest_benchmark.plugin.pytest_sessionfinish",
    "بايتست_بنشمارك_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "pytest_benchmark.plugin.pytest_collection_modifyitems",
    "بايتست_بنشمارك_بلوجين_بيتيست_كونفيجور": "pytest_benchmark.plugin.pytest_configure",
    "بايتست_بنشمارك_بلوجين_جلب_كبو_معلومات": "pytest_benchmark.plugin.get_cpu_info",
    "بايتست_بنشمارك_تابل_تابل_ريسولتس": "pytest_benchmark.table.TableResults",
    "بايتست_بنشمارك_تابل_تابل_ريسولتس_ديسبلي": "pytest_benchmark.table.TableResults.display",
    "بايتست_بنشمارك_تابل_تابل_ريسولتس_كومبوت_سكال": "pytest_benchmark.table.TableResults.compute_scale",
    "بايتست_بنشمارك_تابل_كومبار_بيتوين_ريسولتس": "pytest_benchmark.table.CompareBetweenResults",
    "بايتست_بنشمارك_تابل_كومبار_بيتوين_ريسولتس_ديسبلي": "pytest_benchmark.table.CompareBetweenResults.display",
    "بايتست_بنشمارك_تابل_كومبوت_باسيلين_سكال": "pytest_benchmark.table.compute_baseline_scale",
    "بايتست_بنشمارك_تابل_كومبوت_بيست_ورست": "pytest_benchmark.table.compute_best_worst",
    "بايتست_بنشمارك_تيميرس_كومبوت_تيمير_بريسيسيون": "pytest_benchmark.timers.compute_timer_precision",
    "بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج": "pytest_benchmark.storage.file.FileStorage",
    "بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_جلب": "pytest_benchmark.storage.file.FileStorage.get",
    "بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_حمّل": "pytest_benchmark.storage.file.FileStorage.load",
    "بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_حمّل_بينتشماركس": "pytest_benchmark.storage.file.FileStorage.load_benchmarks",
    "بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_ساف": "pytest_benchmark.storage.file.FileStorage.save",
    "بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_كويري": "pytest_benchmark.storage.file.FileStorage.query",
    "بايتست_بنشمارك_سيسيون_بيرفورمانك_ريجريسيون": "pytest_benchmark.session.PerformanceRegression",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون": "pytest_benchmark.session.BenchmarkSession",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_بريبار_بينتشماركس": "pytest_benchmark.session.BenchmarkSession.prepare_benchmarks",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_بيتيست_ونكونفيجور": "pytest_benchmark.session.BenchmarkSession.pytest_unconfigure",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_تشيك_ريجريسيونس": "pytest_benchmark.session.BenchmarkSession.check_regressions",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_جلب_ماتشين_معلومات": "pytest_benchmark.session.BenchmarkSession.get_machine_info",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_ديسبلي": "pytest_benchmark.session.BenchmarkSession.display",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_ديسبلي_كبروفيل": "pytest_benchmark.session.BenchmarkSession.display_cprofile",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_ساف_جسون": "pytest_benchmark.session.BenchmarkSession.save_json",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_فينيش": "pytest_benchmark.session.BenchmarkSession.finish",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_نوت_كسديست_بينتشمارك": "pytest_benchmark.session.BenchmarkSession.note_xdist_benchmark",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_هاندل_سافينج": "pytest_benchmark.session.BenchmarkSession.handle_saving",
    "بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_هاندل_لودينج": "pytest_benchmark.session.BenchmarkSession.handle_loading",
    "بايتست_بنشمارك_فيكستور_باوس_ينسترومينتاتيون": "pytest_benchmark.fixture.PauseInstrumentation",
    "بايتست_بنشمارك_فيكستور_بينتشمارك_فيكستور": "pytest_benchmark.fixture.BenchmarkFixture",
    "بايتست_بنشمارك_فيكستور_بينتشمارك_فيكستور_باتش": "pytest_benchmark.fixture.BenchmarkFixture.patch",
    "بايتست_بنشمارك_فيكستور_بينتشمارك_فيكستور_بيدانتيك": "pytest_benchmark.fixture.BenchmarkFixture.pedantic",
    "بايتست_بنشمارك_فيكستور_فيكستور_الريدي_وسيد": "pytest_benchmark.fixture.FixtureAlreadyUsed",
    "بايتست_بنشمارك_كسف_CSV_ريسولتس": "pytest_benchmark.csv.CSVResults",
    "بايتست_بنشمارك_كسف_CSV_ريسولتس_ريندير": "pytest_benchmark.csv.CSVResults.render",
    "بايتست_بنشمارك_كلي_أضف_جلوب_ور_ملف": "pytest_benchmark.cli.add_glob_or_file",
    "بايتست_بنشمارك_كلي_تيرمينال_ريبورتير": "pytest_benchmark.cli.TerminalReporter",
    "بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_اكتب": "pytest_benchmark.cli.TerminalReporter.write",
    "بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_اكتب_سطر": "pytest_benchmark.cli.TerminalReporter.write_line",
    "بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_اكتب_سيب": "pytest_benchmark.cli.TerminalReporter.write_sep",
    "بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_ريوريت": "pytest_benchmark.cli.TerminalReporter.rewrite",
    "بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_سطر": "pytest_benchmark.cli.TerminalReporter.line",
    "بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_سيكتيون": "pytest_benchmark.cli.TerminalReporter.section",
    "بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_ينسور_نيولين": "pytest_benchmark.cli.TerminalReporter.ensure_newline",
    "بايتست_بنشمارك_كلي_كوماند_ارجومينت_بارسير": "pytest_benchmark.cli.CommandArgumentParser",
    "بايتست_بنشمارك_كلي_كوماند_ارجومينت_بارسير_أضف_كوماند": "pytest_benchmark.cli.CommandArgumentParser.add_command",
    "بايتست_بنشمارك_كلي_ماك_بارسير": "pytest_benchmark.cli.make_parser",
    "بايتست_بنشمارك_كلي_مين": "pytest_benchmark.cli.main",
    "بايتست_بنشمارك_كلي_هوك_ديسباتش": "pytest_benchmark.cli.HookDispatch",
    "بايتست_بنشمارك_كلي_هيلب_اكتيون": "pytest_benchmark.cli.HelpAction",
    "بايتست_بنشمارك_لوجير_بيتيست_بينتشمارك_وارنينج": "pytest_benchmark.logger.PytestBenchmarkWarning",
    "بايتست_بنشمارك_لوجير_لوجير": "pytest_benchmark.logger.Logger",
    "بايتست_بنشمارك_لوجير_لوجير_خطأ": "pytest_benchmark.logger.Logger.error",
    "بايتست_بنشمارك_لوجير_لوجير_ديبوج": "pytest_benchmark.logger.Logger.debug",
    "بايتست_بنشمارك_لوجير_لوجير_معلومات": "pytest_benchmark.logger.Logger.info",
    "بايتست_بنشمارك_لوجير_لوجير_وارنينج": "pytest_benchmark.logger.Logger.warning",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_جمّع_إحصاءات": "pytest_benchmark.hookspec.pytest_benchmark_group_stats",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_جينيرات_جسون": "pytest_benchmark.hookspec.pytest_benchmark_generate_json",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_جينيرات_كوميت_معلومات": "pytest_benchmark.hookspec.pytest_benchmark_generate_commit_info",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_جينيرات_ماتشين_معلومات": "pytest_benchmark.hookspec.pytest_benchmark_generate_machine_info",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_حدّث_جسون": "pytest_benchmark.hookspec.pytest_benchmark_update_json",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_حدّث_كوميت_معلومات": "pytest_benchmark.hookspec.pytest_benchmark_update_commit_info",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_حدّث_ماتشين_معلومات": "pytest_benchmark.hookspec.pytest_benchmark_update_machine_info",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_سكال_ونيت": "pytest_benchmark.hookspec.pytest_benchmark_scale_unit",
    "بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_كومبار_ماتشين_معلومات": "pytest_benchmark.hookspec.pytest_benchmark_compare_machine_info",
    "بايتست_بنشمارك_وتيلس_أول_ور_قيمة": "pytest_benchmark.utils.first_or_value",
    "بايتست_بنشمارك_وتيلس_اسم_غلاف": "pytest_benchmark.utils.NameWrapper",
    "بايتست_بنشمارك_وتيلس_اسم_فورماتير_تريال": "pytest_benchmark.utils.name_formatter_trial",
    "بايتست_بنشمارك_وتيلس_اسم_فورماتير_شورت": "pytest_benchmark.utils.name_formatter_short",
    "بايتست_بنشمارك_وتيلس_اسم_فورماتير_لونج": "pytest_benchmark.utils.name_formatter_long",
    "بايتست_بنشمارك_وتيلس_اسم_فورماتير_نورمال": "pytest_benchmark.utils.name_formatter_normal",
    "بايتست_بنشمارك_وتيلس_بارس_اسم_فورمات": "pytest_benchmark.utils.parse_name_format",
    "بايتست_بنشمارك_وتيلس_بارس_تيمير": "pytest_benchmark.utils.parse_timer",
    "بايتست_بنشمارك_وتيلس_بارس_ثوانٍ": "pytest_benchmark.utils.parse_seconds",
    "بايتست_بنشمارك_وتيلس_بارس_راوندس": "pytest_benchmark.utils.parse_rounds",
    "بايتست_بنشمارك_وتيلس_بارس_رتّب": "pytest_benchmark.utils.parse_sort",
    "بايتست_بنشمارك_وتيلس_بارس_ساف": "pytest_benchmark.utils.parse_save",
    "بايتست_بنشمارك_وتيلس_بارس_فراكتيون": "pytest_benchmark.utils.parse_fraction",
    "بايتست_بنشمارك_وتيلس_بارس_كبروفيل_لوبس": "pytest_benchmark.utils.parse_cprofile_loops",
    "بايتست_بنشمارك_وتيلس_بارس_كولومنس": "pytest_benchmark.utils.parse_columns",
    "بايتست_بنشمارك_وتيلس_بارس_كومبار_فيل": "pytest_benchmark.utils.parse_compare_fail",
    "بايتست_بنشمارك_وتيلس_بارس_وارموب": "pytest_benchmark.utils.parse_warmup",
    "بايتست_بنشمارك_وتيلس_بارس_يلاستيكسيرتش_ستوراج": "pytest_benchmark.utils.parse_elasticsearch_storage",
    "بايتست_بنشمارك_وتيلس_بيرسينتاج_ريجريسيون_تشيك": "pytest_benchmark.utils.PercentageRegressionCheck",
    "بايتست_بنشمارك_وتيلس_بيرسينتاج_ريجريسيون_تشيك_كومبوت": "pytest_benchmark.utils.PercentageRegressionCheck.compute",
    "بايتست_بنشمارك_وتيلس_ثوانٍ_ديسيمال": "pytest_benchmark.utils.SecondsDecimal",
    "بايتست_بنشمارك_وتيلس_جلب_تاج": "pytest_benchmark.utils.get_tag",
    "بايتست_بنشمارك_وتيلس_جلب_كبروفيل_فونكتيونس": "pytest_benchmark.utils.get_cprofile_functions",
    "بايتست_بنشمارك_وتيلس_جلب_كورينت_وقت": "pytest_benchmark.utils.get_current_time",
    "بايتست_بنشمارك_وتيلس_جلب_كوميت_معلومات": "pytest_benchmark.utils.get_commit_info",
    "بايتست_بنشمارك_وتيلس_جلب_ماتشين_يد": "pytest_benchmark.utils.get_machine_id",
    "بايتست_بنشمارك_وتيلس_حمّل_تيمير": "pytest_benchmark.utils.load_timer",
    "بايتست_بنشمارك_وتيلس_حمّل_ستوراج": "pytest_benchmark.utils.load_storage",
    "بايتست_بنشمارك_وتيلس_ريبورت_بروجريس": "pytest_benchmark.utils.report_progress",
    "بايتست_بنشمارك_وتيلس_ريبورت_نوبروجريس": "pytest_benchmark.utils.report_noprogress",
    "بايتست_بنشمارك_وتيلس_ريبورت_ونلين_بروجريس": "pytest_benchmark.utils.report_online_progress",
    "بايتست_بنشمارك_وتيلس_ريجريسيون_تشيك": "pytest_benchmark.utils.RegressionCheck",
    "بايتست_بنشمارك_وتيلس_ريجريسيون_تشيك_فيلس": "pytest_benchmark.utils.RegressionCheck.fails",
    "بايتست_بنشمارك_وتيلس_ساف_JSON_ينكودير": "pytest_benchmark.utils.SafeJSONEncoder",
    "بايتست_بنشمارك_وتيلس_ساف_JSON_ينكودير_افتراضي": "pytest_benchmark.utils.SafeJSONEncoder.default",
    "بايتست_بنشمارك_وتيلس_ساف_دومبس": "pytest_benchmark.utils.safe_dumps",
    "بايتست_بنشمارك_وتيلس_سلوجيفي": "pytest_benchmark.utils.slugify",
    "بايتست_بنشمارك_وتيلس_سوبروسيس_اوتبوت": "pytest_benchmark.utils.subprocess_output",
    "بايتست_بنشمارك_وتيلس_شورت_فيلينام": "pytest_benchmark.utils.short_filename",
    "بايتست_بنشمارك_وتيلس_فالباك": "pytest_benchmark.utils.Fallback",
    "بايتست_بنشمارك_وتيلس_فالباك_ريجيستير": "pytest_benchmark.utils.Fallback.register",
    "بايتست_بنشمارك_وتيلس_فرق_ريجريسيون_تشيك": "pytest_benchmark.utils.DifferenceRegressionCheck",
    "بايتست_بنشمارك_وتيلس_فرق_ريجريسيون_تشيك_كومبوت": "pytest_benchmark.utils.DifferenceRegressionCheck.compute",
    "بايتست_بنشمارك_وتيلس_فورمات_وقت": "pytest_benchmark.utils.format_time",
    "بايتست_بنشمارك_وتيلس_فونكنام": "pytest_benchmark.utils.funcname",
    "بايتست_بنشمارك_وتيلس_كلونيفونك": "pytest_benchmark.utils.clonefunc",
    "بايتست_بنشمارك_وتيلس_كونسيستينت_دومبس": "pytest_benchmark.utils.consistent_dumps",
    "بايتست_بنشمارك_وتيلس_مخزّن_بروبيرتي": "pytest_benchmark.utils.cached_property",
    "بايتست_بنشمارك_وتيلس_وبيراتيونس_ونيت": "pytest_benchmark.utils.operations_unit",
    "بايتست_بنشمارك_وتيلس_وقت_ونيت": "pytest_benchmark.utils.time_unit",
    "بايتست_بنشمارك_وتيلس_ين_أي_بارينت": "pytest_benchmark.utils.in_any_parent",
}

PYTEST_BENCHMARK_CONSTS = {
    "بايتست_بنشمارك_تابل_DELTA": "pytest_benchmark.table.DELTA",
    "بايتست_بنشمارك_تابل_اليجنيد_رقم_FMT": "pytest_benchmark.table.ALIGNED_NUMBER_FMT",
    "بايتست_بنشمارك_تابل_رقم_FMT": "pytest_benchmark.table.NUMBER_FMT",
    "بايتست_بنشمارك_كلي_كومبار_HELP": "pytest_benchmark.cli.COMPARE_HELP",
    "بايتست_بنشمارك_لوجير_لوجير_QUIET": "pytest_benchmark.logger.Logger.QUIET",
    "بايتست_بنشمارك_لوجير_لوجير_فيربوس": "pytest_benchmark.logger.Logger.VERBOSE",
    "بايتست_بنشمارك_لوجير_لوجير_نورمال": "pytest_benchmark.logger.Logger.NORMAL",
}

IMPORT_MODULES = ['pytest_benchmark', 'pytest_benchmark.cli', 'pytest_benchmark.csv', 'pytest_benchmark.fixture', 'pytest_benchmark.hookspec', 'pytest_benchmark.logger', 'pytest_benchmark.plugin', 'pytest_benchmark.session', 'pytest_benchmark.stats', 'pytest_benchmark.storage.file', 'pytest_benchmark.table', 'pytest_benchmark.timers', 'pytest_benchmark.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_benchmark)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_BENCHMARK_HELP = [
    "# pytest_benchmark - قياس الأداء داخل pytest",
]

_PYTEST_BENCHMARK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_benchmark_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_BENCHMARK_CONSTS:
        return PYTEST_BENCHMARK_CONSTS[word]
    if word in PYTEST_BENCHMARK_FUNCS:
        return PYTEST_BENCHMARK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_BENCHMARK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_BENCHMARK_TOKEN.sub(_pytest_benchmark_replace, text)
