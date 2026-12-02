# مكتبة pytest_benchmark للغة APL

قياس الأداء داخل pytest. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_benchmark`.

## التثبيت

```
عمار مكتبة تحميل pytest_benchmark
```

أو من داخل مشروعك:

```apl
استورد pytest_benchmark
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_benchmark`، فلازم تكون متسطبة:

```
pip install pytest-benchmark
```

## الكلمات اللي بتضيفها

**165 عنصراً عربياً** (الدوال: 158، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بايتست_بنشمارك_إحصاءات_إحصاءات` | `pytest_benchmark.stats.Stats` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_أدنى` | `pytest_benchmark.stats.Stats.min` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_أقصى` | `pytest_benchmark.stats.Stats.max` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_إجمالي` | `pytest_benchmark.stats.Stats.total` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_اس_قاموس` | `pytest_benchmark.stats.Stats.as_dict` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_اوتليرس` | `pytest_benchmark.stats.Stats.outliers` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_حدّث` | `pytest_benchmark.stats.Stats.update` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_راوندس` | `pytest_benchmark.stats.Stats.rounds` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_ستديف` | `pytest_benchmark.stats.Stats.stddev` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_ق_1` | `pytest_benchmark.stats.Stats.q1` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_ق_3` | `pytest_benchmark.stats.Stats.q3` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_لد_15_يقر` | `pytest_benchmark.stats.Stats.ld15iqr` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_متوسط` | `pytest_benchmark.stats.Stats.mean` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_مرتب_بيانات` | `pytest_benchmark.stats.Stats.sorted_data` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_هد_15_يقر` | `pytest_benchmark.stats.Stats.hd15iqr` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_وبس` | `pytest_benchmark.stats.Stats.ops` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_وسيط` | `pytest_benchmark.stats.Stats.median` | دالة |
| `بايتست_بنشمارك_إحصاءات_إحصاءات_يقر` | `pytest_benchmark.stats.Stats.iqr` | دالة |
| `بايتست_بنشمارك_إحصاءات_ميتاداتا` | `pytest_benchmark.stats.Metadata` | دالة |
| `بايتست_بنشمارك_إحصاءات_ميتاداتا_اس_قاموس` | `pytest_benchmark.stats.Metadata.as_dict` | دالة |
| `بايتست_بنشمارك_إحصاءات_ميتاداتا_جلب` | `pytest_benchmark.stats.Metadata.get` | دالة |
| `بايتست_بنشمارك_إحصاءات_ميتاداتا_حدّث` | `pytest_benchmark.stats.Metadata.update` | دالة |
| `بايتست_بنشمارك_إحصاءات_نورماليز_إحصاءات` | `pytest_benchmark.stats.normalize_stats` | دالة |
| `بايتست_بنشمارك_بلوجين_أضف_جلوبال_خيارات` | `pytest_benchmark.plugin.add_global_options` | دالة |
| `بايتست_بنشمارك_بلوجين_أضف_ديسبلي_خيارات` | `pytest_benchmark.plugin.add_display_options` | دالة |
| `بايتست_بنشمارك_بلوجين_أضف_كسف_خيارات` | `pytest_benchmark.plugin.add_csv_options` | دالة |
| `بايتست_بنشمارك_بلوجين_أضف_هيستوجرام_خيارات` | `pytest_benchmark.plugin.add_histogram_options` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_ادهوكس` | `pytest_benchmark.plugin.pytest_addhooks` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_ادوبتيون` | `pytest_benchmark.plugin.pytest_addoption` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_جمّع_إحصاءات` | `pytest_benchmark.plugin.pytest_benchmark_group_stats` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_جينيرات_جسون` | `pytest_benchmark.plugin.pytest_benchmark_generate_json` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_جينيرات_كوميت_معلومات` | `pytest_benchmark.plugin.pytest_benchmark_generate_commit_info` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_جينيرات_ماتشين_معلومات` | `pytest_benchmark.plugin.pytest_benchmark_generate_machine_info` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_سكال_ونيت` | `pytest_benchmark.plugin.pytest_benchmark_scale_unit` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_بينتشمارك_كومبار_ماتشين_معلومات` | `pytest_benchmark.plugin.pytest_benchmark_compare_machine_info` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_تيرمينال_سوماري` | `pytest_benchmark.plugin.pytest_terminal_summary` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_رونتيست_سيتوب` | `pytest_benchmark.plugin.pytest_runtest_setup` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_رونتيست_ماكيريبورت` | `pytest_benchmark.plugin.pytest_runtest_makereport` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_ريبورت_هيدير` | `pytest_benchmark.plugin.pytest_report_header` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_سيسيونفينيش` | `pytest_benchmark.plugin.pytest_sessionfinish` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_كوليكتيون_موديفيتيمس` | `pytest_benchmark.plugin.pytest_collection_modifyitems` | دالة |
| `بايتست_بنشمارك_بلوجين_بيتيست_كونفيجور` | `pytest_benchmark.plugin.pytest_configure` | دالة |
| `بايتست_بنشمارك_بلوجين_جلب_كبو_معلومات` | `pytest_benchmark.plugin.get_cpu_info` | دالة |
| `بايتست_بنشمارك_تابل_تابل_ريسولتس` | `pytest_benchmark.table.TableResults` | دالة |
| `بايتست_بنشمارك_تابل_تابل_ريسولتس_ديسبلي` | `pytest_benchmark.table.TableResults.display` | دالة |
| `بايتست_بنشمارك_تابل_تابل_ريسولتس_كومبوت_سكال` | `pytest_benchmark.table.TableResults.compute_scale` | دالة |
| `بايتست_بنشمارك_تابل_كومبار_بيتوين_ريسولتس` | `pytest_benchmark.table.CompareBetweenResults` | دالة |
| `بايتست_بنشمارك_تابل_كومبار_بيتوين_ريسولتس_ديسبلي` | `pytest_benchmark.table.CompareBetweenResults.display` | دالة |
| `بايتست_بنشمارك_تابل_كومبوت_باسيلين_سكال` | `pytest_benchmark.table.compute_baseline_scale` | دالة |
| `بايتست_بنشمارك_تابل_كومبوت_بيست_ورست` | `pytest_benchmark.table.compute_best_worst` | دالة |
| `بايتست_بنشمارك_تيميرس_كومبوت_تيمير_بريسيسيون` | `pytest_benchmark.timers.compute_timer_precision` | دالة |
| `بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج` | `pytest_benchmark.storage.file.FileStorage` | دالة |
| `بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_جلب` | `pytest_benchmark.storage.file.FileStorage.get` | دالة |
| `بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_حمّل` | `pytest_benchmark.storage.file.FileStorage.load` | دالة |
| `بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_حمّل_بينتشماركس` | `pytest_benchmark.storage.file.FileStorage.load_benchmarks` | دالة |
| `بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_ساف` | `pytest_benchmark.storage.file.FileStorage.save` | دالة |
| `بايتست_بنشمارك_ستوراج_ملف_ملف_ستوراج_كويري` | `pytest_benchmark.storage.file.FileStorage.query` | دالة |
| `بايتست_بنشمارك_سيسيون_بيرفورمانك_ريجريسيون` | `pytest_benchmark.session.PerformanceRegression` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون` | `pytest_benchmark.session.BenchmarkSession` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_بريبار_بينتشماركس` | `pytest_benchmark.session.BenchmarkSession.prepare_benchmarks` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_بيتيست_ونكونفيجور` | `pytest_benchmark.session.BenchmarkSession.pytest_unconfigure` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_تشيك_ريجريسيونس` | `pytest_benchmark.session.BenchmarkSession.check_regressions` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_جلب_ماتشين_معلومات` | `pytest_benchmark.session.BenchmarkSession.get_machine_info` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_ديسبلي` | `pytest_benchmark.session.BenchmarkSession.display` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_ديسبلي_كبروفيل` | `pytest_benchmark.session.BenchmarkSession.display_cprofile` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_ساف_جسون` | `pytest_benchmark.session.BenchmarkSession.save_json` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_فينيش` | `pytest_benchmark.session.BenchmarkSession.finish` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_نوت_كسديست_بينتشمارك` | `pytest_benchmark.session.BenchmarkSession.note_xdist_benchmark` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_هاندل_سافينج` | `pytest_benchmark.session.BenchmarkSession.handle_saving` | دالة |
| `بايتست_بنشمارك_سيسيون_بينتشمارك_سيسيون_هاندل_لودينج` | `pytest_benchmark.session.BenchmarkSession.handle_loading` | دالة |
| `بايتست_بنشمارك_فيكستور_باوس_ينسترومينتاتيون` | `pytest_benchmark.fixture.PauseInstrumentation` | دالة |
| `بايتست_بنشمارك_فيكستور_بينتشمارك_فيكستور` | `pytest_benchmark.fixture.BenchmarkFixture` | دالة |
| `بايتست_بنشمارك_فيكستور_بينتشمارك_فيكستور_باتش` | `pytest_benchmark.fixture.BenchmarkFixture.patch` | دالة |
| `بايتست_بنشمارك_فيكستور_بينتشمارك_فيكستور_بيدانتيك` | `pytest_benchmark.fixture.BenchmarkFixture.pedantic` | دالة |
| `بايتست_بنشمارك_فيكستور_فيكستور_الريدي_وسيد` | `pytest_benchmark.fixture.FixtureAlreadyUsed` | دالة |
| `بايتست_بنشمارك_كسف_CSV_ريسولتس` | `pytest_benchmark.csv.CSVResults` | دالة |
| `بايتست_بنشمارك_كسف_CSV_ريسولتس_ريندير` | `pytest_benchmark.csv.CSVResults.render` | دالة |
| `بايتست_بنشمارك_كلي_أضف_جلوب_ور_ملف` | `pytest_benchmark.cli.add_glob_or_file` | دالة |
| `بايتست_بنشمارك_كلي_تيرمينال_ريبورتير` | `pytest_benchmark.cli.TerminalReporter` | دالة |
| `بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_اكتب` | `pytest_benchmark.cli.TerminalReporter.write` | دالة |
| `بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_اكتب_سطر` | `pytest_benchmark.cli.TerminalReporter.write_line` | دالة |
| `بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_اكتب_سيب` | `pytest_benchmark.cli.TerminalReporter.write_sep` | دالة |
| `بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_ريوريت` | `pytest_benchmark.cli.TerminalReporter.rewrite` | دالة |
| `بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_سطر` | `pytest_benchmark.cli.TerminalReporter.line` | دالة |
| `بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_سيكتيون` | `pytest_benchmark.cli.TerminalReporter.section` | دالة |
| `بايتست_بنشمارك_كلي_تيرمينال_ريبورتير_ينسور_نيولين` | `pytest_benchmark.cli.TerminalReporter.ensure_newline` | دالة |
| `بايتست_بنشمارك_كلي_كوماند_ارجومينت_بارسير` | `pytest_benchmark.cli.CommandArgumentParser` | دالة |
| `بايتست_بنشمارك_كلي_كوماند_ارجومينت_بارسير_أضف_كوماند` | `pytest_benchmark.cli.CommandArgumentParser.add_command` | دالة |
| `بايتست_بنشمارك_كلي_ماك_بارسير` | `pytest_benchmark.cli.make_parser` | دالة |
| `بايتست_بنشمارك_كلي_مين` | `pytest_benchmark.cli.main` | دالة |
| `بايتست_بنشمارك_كلي_هوك_ديسباتش` | `pytest_benchmark.cli.HookDispatch` | دالة |
| `بايتست_بنشمارك_كلي_هيلب_اكتيون` | `pytest_benchmark.cli.HelpAction` | دالة |
| `بايتست_بنشمارك_لوجير_بيتيست_بينتشمارك_وارنينج` | `pytest_benchmark.logger.PytestBenchmarkWarning` | دالة |
| `بايتست_بنشمارك_لوجير_لوجير` | `pytest_benchmark.logger.Logger` | دالة |
| `بايتست_بنشمارك_لوجير_لوجير_خطأ` | `pytest_benchmark.logger.Logger.error` | دالة |
| `بايتست_بنشمارك_لوجير_لوجير_ديبوج` | `pytest_benchmark.logger.Logger.debug` | دالة |
| `بايتست_بنشمارك_لوجير_لوجير_معلومات` | `pytest_benchmark.logger.Logger.info` | دالة |
| `بايتست_بنشمارك_لوجير_لوجير_وارنينج` | `pytest_benchmark.logger.Logger.warning` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_جمّع_إحصاءات` | `pytest_benchmark.hookspec.pytest_benchmark_group_stats` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_جينيرات_جسون` | `pytest_benchmark.hookspec.pytest_benchmark_generate_json` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_جينيرات_كوميت_معلومات` | `pytest_benchmark.hookspec.pytest_benchmark_generate_commit_info` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_جينيرات_ماتشين_معلومات` | `pytest_benchmark.hookspec.pytest_benchmark_generate_machine_info` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_حدّث_جسون` | `pytest_benchmark.hookspec.pytest_benchmark_update_json` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_حدّث_كوميت_معلومات` | `pytest_benchmark.hookspec.pytest_benchmark_update_commit_info` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_حدّث_ماتشين_معلومات` | `pytest_benchmark.hookspec.pytest_benchmark_update_machine_info` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_سكال_ونيت` | `pytest_benchmark.hookspec.pytest_benchmark_scale_unit` | دالة |
| `بايتست_بنشمارك_هوكسبيك_بيتيست_بينتشمارك_كومبار_ماتشين_معلومات` | `pytest_benchmark.hookspec.pytest_benchmark_compare_machine_info` | دالة |
| `بايتست_بنشمارك_وتيلس_أول_ور_قيمة` | `pytest_benchmark.utils.first_or_value` | دالة |
| `بايتست_بنشمارك_وتيلس_اسم_غلاف` | `pytest_benchmark.utils.NameWrapper` | دالة |
| `بايتست_بنشمارك_وتيلس_اسم_فورماتير_تريال` | `pytest_benchmark.utils.name_formatter_trial` | دالة |
| `بايتست_بنشمارك_وتيلس_اسم_فورماتير_شورت` | `pytest_benchmark.utils.name_formatter_short` | دالة |
| `بايتست_بنشمارك_وتيلس_اسم_فورماتير_لونج` | `pytest_benchmark.utils.name_formatter_long` | دالة |
| `بايتست_بنشمارك_وتيلس_اسم_فورماتير_نورمال` | `pytest_benchmark.utils.name_formatter_normal` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_اسم_فورمات` | `pytest_benchmark.utils.parse_name_format` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_تيمير` | `pytest_benchmark.utils.parse_timer` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_ثوانٍ` | `pytest_benchmark.utils.parse_seconds` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_راوندس` | `pytest_benchmark.utils.parse_rounds` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_رتّب` | `pytest_benchmark.utils.parse_sort` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_ساف` | `pytest_benchmark.utils.parse_save` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_فراكتيون` | `pytest_benchmark.utils.parse_fraction` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_كبروفيل_لوبس` | `pytest_benchmark.utils.parse_cprofile_loops` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_كولومنس` | `pytest_benchmark.utils.parse_columns` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_كومبار_فيل` | `pytest_benchmark.utils.parse_compare_fail` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_وارموب` | `pytest_benchmark.utils.parse_warmup` | دالة |
| `بايتست_بنشمارك_وتيلس_بارس_يلاستيكسيرتش_ستوراج` | `pytest_benchmark.utils.parse_elasticsearch_storage` | دالة |
| `بايتست_بنشمارك_وتيلس_بيرسينتاج_ريجريسيون_تشيك` | `pytest_benchmark.utils.PercentageRegressionCheck` | دالة |
| `بايتست_بنشمارك_وتيلس_بيرسينتاج_ريجريسيون_تشيك_كومبوت` | `pytest_benchmark.utils.PercentageRegressionCheck.compute` | دالة |
| `بايتست_بنشمارك_وتيلس_ثوانٍ_ديسيمال` | `pytest_benchmark.utils.SecondsDecimal` | دالة |
| `بايتست_بنشمارك_وتيلس_جلب_تاج` | `pytest_benchmark.utils.get_tag` | دالة |
| `بايتست_بنشمارك_وتيلس_جلب_كبروفيل_فونكتيونس` | `pytest_benchmark.utils.get_cprofile_functions` | دالة |
| `بايتست_بنشمارك_وتيلس_جلب_كورينت_وقت` | `pytest_benchmark.utils.get_current_time` | دالة |
| `بايتست_بنشمارك_وتيلس_جلب_كوميت_معلومات` | `pytest_benchmark.utils.get_commit_info` | دالة |
| `بايتست_بنشمارك_وتيلس_جلب_ماتشين_يد` | `pytest_benchmark.utils.get_machine_id` | دالة |
| `بايتست_بنشمارك_وتيلس_حمّل_تيمير` | `pytest_benchmark.utils.load_timer` | دالة |
| `بايتست_بنشمارك_وتيلس_حمّل_ستوراج` | `pytest_benchmark.utils.load_storage` | دالة |
| `بايتست_بنشمارك_وتيلس_ريبورت_بروجريس` | `pytest_benchmark.utils.report_progress` | دالة |
| `بايتست_بنشمارك_وتيلس_ريبورت_نوبروجريس` | `pytest_benchmark.utils.report_noprogress` | دالة |
| `بايتست_بنشمارك_وتيلس_ريبورت_ونلين_بروجريس` | `pytest_benchmark.utils.report_online_progress` | دالة |
| `بايتست_بنشمارك_وتيلس_ريجريسيون_تشيك` | `pytest_benchmark.utils.RegressionCheck` | دالة |
| `بايتست_بنشمارك_وتيلس_ريجريسيون_تشيك_فيلس` | `pytest_benchmark.utils.RegressionCheck.fails` | دالة |
| `بايتست_بنشمارك_وتيلس_ساف_JSON_ينكودير` | `pytest_benchmark.utils.SafeJSONEncoder` | دالة |
| `بايتست_بنشمارك_وتيلس_ساف_JSON_ينكودير_افتراضي` | `pytest_benchmark.utils.SafeJSONEncoder.default` | دالة |
| `بايتست_بنشمارك_وتيلس_ساف_دومبس` | `pytest_benchmark.utils.safe_dumps` | دالة |
| `بايتست_بنشمارك_وتيلس_سلوجيفي` | `pytest_benchmark.utils.slugify` | دالة |
| `بايتست_بنشمارك_وتيلس_سوبروسيس_اوتبوت` | `pytest_benchmark.utils.subprocess_output` | دالة |
| `بايتست_بنشمارك_وتيلس_شورت_فيلينام` | `pytest_benchmark.utils.short_filename` | دالة |
| `بايتست_بنشمارك_وتيلس_فالباك` | `pytest_benchmark.utils.Fallback` | دالة |
| `بايتست_بنشمارك_وتيلس_فالباك_ريجيستير` | `pytest_benchmark.utils.Fallback.register` | دالة |
| `بايتست_بنشمارك_وتيلس_فرق_ريجريسيون_تشيك` | `pytest_benchmark.utils.DifferenceRegressionCheck` | دالة |
| `بايتست_بنشمارك_وتيلس_فرق_ريجريسيون_تشيك_كومبوت` | `pytest_benchmark.utils.DifferenceRegressionCheck.compute` | دالة |
| `بايتست_بنشمارك_وتيلس_فورمات_وقت` | `pytest_benchmark.utils.format_time` | دالة |
| `بايتست_بنشمارك_وتيلس_فونكنام` | `pytest_benchmark.utils.funcname` | دالة |
| `بايتست_بنشمارك_وتيلس_كلونيفونك` | `pytest_benchmark.utils.clonefunc` | دالة |
| `بايتست_بنشمارك_وتيلس_كونسيستينت_دومبس` | `pytest_benchmark.utils.consistent_dumps` | دالة |
| `بايتست_بنشمارك_وتيلس_مخزّن_بروبيرتي` | `pytest_benchmark.utils.cached_property` | دالة |
| `بايتست_بنشمارك_وتيلس_وبيراتيونس_ونيت` | `pytest_benchmark.utils.operations_unit` | دالة |
| `بايتست_بنشمارك_وتيلس_وقت_ونيت` | `pytest_benchmark.utils.time_unit` | دالة |
| `بايتست_بنشمارك_وتيلس_ين_أي_بارينت` | `pytest_benchmark.utils.in_any_parent` | دالة |
| `بايتست_بنشمارك_تابل_DELTA` | `pytest_benchmark.table.DELTA` | ثابت |
| `بايتست_بنشمارك_تابل_اليجنيد_رقم_FMT` | `pytest_benchmark.table.ALIGNED_NUMBER_FMT` | ثابت |
| `بايتست_بنشمارك_تابل_رقم_FMT` | `pytest_benchmark.table.NUMBER_FMT` | ثابت |
| `بايتست_بنشمارك_كلي_كومبار_HELP` | `pytest_benchmark.cli.COMPARE_HELP` | ثابت |
| `بايتست_بنشمارك_لوجير_لوجير_QUIET` | `pytest_benchmark.logger.Logger.QUIET` | ثابت |
| `بايتست_بنشمارك_لوجير_لوجير_فيربوس` | `pytest_benchmark.logger.Logger.VERBOSE` | ثابت |
| `بايتست_بنشمارك_لوجير_لوجير_نورمال` | `pytest_benchmark.logger.Logger.NORMAL` | ثابت |
