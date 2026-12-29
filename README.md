Last updated: 2026-12-08

# مكتبة container_guts للغة APL

مكتبة container_guts للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `container_guts`.

## التثبيت

```
عمار مكتبة تحميل container_guts
```

أو من داخل مشروعك:

```apl
استورد container_guts
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `container_guts`، فلازم تكون متسطبة:

```
pip install container-guts
```

## الكلمات اللي بتضيفها

**125 عنصراً عربياً** (الدوال: 96، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونتينير_جوتس_كلينت_جلب_بارسير` | `container_guts.client.get_parser` | دالة |
| `كونتينير_جوتس_كلينت_ديف_مين` | `container_guts.client.diff.main` | دالة |
| `كونتينير_جوتس_كلينت_سيميلار_مين` | `container_guts.client.similar.main` | دالة |
| `كونتينير_جوتس_كلينت_شغّل` | `container_guts.client.run` | دالة |
| `كونتينير_جوتس_كلينت_مانيفيست_مين` | `container_guts.client.manifest.main` | دالة |
| `كونتينير_جوتس_لوجير_أضف_بريفيكس` | `container_guts.logger.add_prefix` | دالة |
| `كونتينير_جوتس_لوجير_سجل_كولورس` | `container_guts.logger.LogColors` | دالة |
| `كونتينير_جوتس_لوجير_سيتوب_لوجير` | `container_guts.logger.setup_logger` | دالة |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير` | `container_guts.logger.ColorizingStreamHandler` | دالة |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_ديكورات` | `container_guts.logger.ColorizingStreamHandler.decorate` | دالة |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_كان_كولور_تي` | `container_guts.logger.ColorizingStreamHandler.can_color_tty` | دالة |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_يميت` | `container_guts.logger.ColorizingStreamHandler.emit` | دالة |
| `كونتينير_جوتس_لوجير_لوجير` | `container_guts.logger.Logger` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_بروجريس` | `container_guts.logger.Logger.progress` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_خطأ` | `container_guts.logger.Logger.error` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_ديبوج` | `container_guts.logger.Logger.debug` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_شيلكمد` | `container_guts.logger.Logger.shellcmd` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_ضبط_تدفق_هاندلير` | `container_guts.logger.Logger.set_stream_handler` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_ضبط_ليفيل` | `container_guts.logger.Logger.set_level` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_كلينوب` | `container_guts.logger.Logger.cleanup` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_لوكاتيون` | `container_guts.logger.Logger.location` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_معلومات` | `container_guts.logger.Logger.info` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_نص_هاندلير` | `container_guts.logger.Logger.text_handler` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_هاندلير` | `container_guts.logger.Logger.handler` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_وارنينج` | `container_guts.logger.Logger.warning` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_يكسيت` | `container_guts.logger.Logger.exit` | دالة |
| `كونتينير_جوتس_لوجير_لوجير_يلو` | `container_guts.logger.Logger.yellow` | دالة |
| `كونتينير_جوتس_لوجير_ونديرلين` | `container_guts.logger.underline` | دالة |
| `كونتينير_جوتس_مين_داتاباس_داتاباس` | `container_guts.main.database.Database` | دالة |
| `كونتينير_جوتس_مين_داتاباس_داتاباس_تكرار_كونتينيرس` | `container_guts.main.database.Database.iter_containers` | دالة |
| `كونتينير_جوتس_مين_داتاباس_داتاباس_ديف` | `container_guts.main.database.Database.diff` | دالة |
| `كونتينير_جوتس_مين_داتاباس_داتاباس_سيميلار` | `container_guts.main.database.Database.similar` | دالة |
| `كونتينير_جوتس_مين_داتاباس_داتاباس_ضبط_داتاباس` | `container_guts.main.database.Database.set_database` | دالة |
| `كونتينير_جوتس_مين_داتاباس_داتاباس_كلون` | `container_guts.main.database.Database.clone` | دالة |
| `كونتينير_جوتس_مين_داتاباس_داتاباس_كلينوب` | `container_guts.main.database.Database.cleanup` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور` | `container_guts.main.client.ManifestGenerator` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_تراك` | `container_guts.main.client.ManifestGenerator.trace` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_جلب_كونتينير` | `container_guts.main.client.ManifestGenerator.get_container` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_جلب_مانيفيستس` | `container_guts.main.client.ManifestGenerator.get_manifests` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_جلب_ينفيرونمينت_باثس` | `container_guts.main.client.ManifestGenerator.get_environment_paths` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_ديف` | `container_guts.main.client.ManifestGenerator.diff` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_ساف_مسار` | `container_guts.main.client.ManifestGenerator.save_path` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_سيميلار` | `container_guts.main.client.ManifestGenerator.similar` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_شغّل` | `container_guts.main.client.ManifestGenerator.run` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_يكسبلور_باثس` | `container_guts.main.client.ManifestGenerator.explore_paths` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_يكستراكت` | `container_guts.main.client.ManifestGenerator.extract` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_يكستراكت_فيليسيستيم` | `container_guts.main.client.ManifestGenerator.extract_filesystem` | دالة |
| `كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_ينيت_كونتينير_تيتش` | `container_guts.main.client.ManifestGenerator.init_container_tech` | دالة |
| `كونتينير_جوتس_مين_كومبات_دوكيرفيل_بارس_دوكيرفيل` | `container_guts.main.compat.dockerfile.parse_dockerfile` | دالة |
| `كونتينير_جوتس_مين_كومبات_دوكيرفيل_بارس_شغّل` | `container_guts.main.compat.dockerfile.parse_run` | دالة |
| `كونتينير_جوتس_مين_كومبات_دوكيرفيل_بارس_فروم` | `container_guts.main.compat.dockerfile.parse_from` | دالة |
| `كونتينير_جوتس_مين_كومبات_دوكيرفيل_بارس_ينف` | `container_guts.main.compat.dockerfile.parse_env` | دالة |
| `كونتينير_جوتس_مين_كومبات_دوكيرفيل_جلب_أساس_يماج_إعداد` | `container_guts.main.compat.dockerfile.get_base_image_config` | دالة |
| `كونتينير_جوتس_مين_كومبات_دوكيرفيل_فورمات_فور_وسي_كومبات` | `container_guts.main.compat.dockerfile.format_for_oci_compat` | دالة |
| `كونتينير_جوتس_مين_كومبات_دوكيرفيل_ينفير_ريكويريمينتس_فروم_يماج_إعداد` | `container_guts.main.compat.dockerfile.infer_requirements_from_image_config` | دالة |
| `كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور` | `container_guts.main.compat.client.CompatGenerator` | دالة |
| `كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_جلب_كونتينير` | `container_guts.main.compat.client.CompatGenerator.get_container` | دالة |
| `كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_جلب_مانيفيستس` | `container_guts.main.compat.client.CompatGenerator.get_manifests` | دالة |
| `كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_جينيرات` | `container_guts.main.compat.client.CompatGenerator.generate` | دالة |
| `كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_ساف_مسار` | `container_guts.main.compat.client.CompatGenerator.save_path` | دالة |
| `كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_ينيت_كونتينير_تيتش` | `container_guts.main.compat.client.CompatGenerator.init_container_tech` | دالة |
| `كونتينير_جوتس_مين_كونتينير_أساس_كونتينير_اسم` | `container_guts.main.container.base.ContainerName` | دالة |
| `كونتينير_جوتس_مين_كونتينير_أساس_كونتينير_اسم_بارس` | `container_guts.main.container.base.ContainerName.parse` | دالة |
| `كونتينير_جوتس_مين_كونتينير_أساس_كونتينير_تيتشنولوجي` | `container_guts.main.container.base.ContainerTechnology` | دالة |
| `كونتينير_جوتس_مين_كونتينير_أساس_كونتينير_تيتشنولوجي_استدعاء` | `container_guts.main.container.base.ContainerTechnology.call` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير` | `container_guts.main.container.docker.DockerContainer` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_بول` | `container_guts.main.container.docker.DockerContainer.pull` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_تاج` | `container_guts.main.container.docker.DockerContainer.tag` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_جلب_كونتينير` | `container_guts.main.container.docker.DockerContainer.get_container` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_شغّل` | `container_guts.main.container.docker.DockerContainer.run` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_شيل` | `container_guts.main.container.docker.DockerContainer.shell` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_كلينوب` | `container_guts.main.container.docker.DockerContainer.cleanup` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_يكسبورت` | `container_guts.main.container.docker.DockerContainer.export` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_يكسيكوت` | `container_guts.main.container.docker.DockerContainer.execute` | دالة |
| `كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_ينسبيكت` | `container_guts.main.container.docker.DockerContainer.inspect` | دالة |
| `كونتينير_جوتس_مين_كونتينير_مزخرف_ينسور_كونتينير` | `container_guts.main.container.decorator.ensure_container` | دالة |
| `كونتينير_جوتس_وتيلس_تيرمينال_جلب_وسيرهوم` | `container_guts.utils.terminal.get_userhome` | دالة |
| `كونتينير_جوتس_وتيلس_تيرمينال_جلب_ينستالدير` | `container_guts.utils.terminal.get_installdir` | دالة |
| `كونتينير_جوتس_وتيلس_تيرمينال_شغّل_كوماند` | `container_guts.utils.terminal.run_command` | دالة |
| `كونتينير_جوتس_وتيلس_تيرمينال_كونفيرم_اكتيون` | `container_guts.utils.terminal.confirm_action` | دالة |
| `كونتينير_جوتس_وتيلس_تيرمينال_ينسور_نو_يكسترا` | `container_guts.utils.terminal.ensure_no_extra` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_احذف_إلى_أساس` | `container_guts.utils.fileio.remove_to_base` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_اقرأ_جسون` | `container_guts.utils.fileio.read_json` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_اقرأ_ملف` | `container_guts.utils.fileio.read_file` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_اكتب_جسون` | `container_guts.utils.fileio.write_json` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_اكتب_ملف` | `container_guts.utils.fileio.write_file` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_برينت_جسون` | `container_guts.utils.fileio.print_json` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_جلب_تمبدير` | `container_guts.utils.fileio.get_tmpdir` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_جلب_تمبفيل` | `container_guts.utils.fileio.get_tmpfile` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_جلب_ملف_هاش` | `container_guts.utils.fileio.get_file_hash` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_ريكورسيف_جد` | `container_guts.utils.fileio.recursive_find` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_كان_بي_ديليتيد` | `container_guts.utils.fileio.can_be_deleted` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_كريتيون_تاريخ` | `container_guts.utils.fileio.creation_date` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_كوبيفيل` | `container_guts.utils.fileio.copyfile` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_مكدير_ب` | `container_guts.utils.fileio.mkdir_p` | دالة |
| `كونتينير_جوتس_وتيلس_فيليو_مكديرب` | `container_guts.utils.fileio.mkdirp` | دالة |
| `كونتينير_جوتس_فيرسيون_EMAIL` | `container_guts.version.EMAIL` | ثابت |
| `كونتينير_جوتس_فيرسيون_NAME` | `container_guts.version.NAME` | ثابت |
| `كونتينير_جوتس_فيرسيون_اوثور` | `container_guts.version.AUTHOR` | ثابت |
| `كونتينير_جوتس_فيرسيون_باكاج_URL` | `container_guts.version.PACKAGE_URL` | ثابت |
| `كونتينير_جوتس_فيرسيون_ديسكريبتيون` | `container_guts.version.DESCRIPTION` | ثابت |
| `كونتينير_جوتس_فيرسيون_كيوردس` | `container_guts.version.KEYWORDS` | ثابت |
| `كونتينير_جوتس_فيرسيون_ليسينس` | `container_guts.version.LICENSE` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_BOLD` | `container_guts.logger.LogColors.BOLD` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_ENDC` | `container_guts.logger.LogColors.ENDC` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_RED` | `container_guts.logger.LogColors.RED` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_بوربل` | `container_guts.logger.LogColors.PURPLE` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_وارنينج` | `container_guts.logger.LogColors.WARNING` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_وكبلوي` | `container_guts.logger.LogColors.OKBLUE` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_وكجرين` | `container_guts.logger.LogColors.OKGREEN` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_وكسيان` | `container_guts.logger.LogColors.OKCYAN` | ثابت |
| `كونتينير_جوتس_لوجير_سجل_كولورس_ونديرلين` | `container_guts.logger.LogColors.UNDERLINE` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_BLACK` | `container_guts.logger.ColorizingStreamHandler.BLACK` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_BLUE` | `container_guts.logger.ColorizingStreamHandler.BLUE` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_BOLD_SEQ` | `container_guts.logger.ColorizingStreamHandler.BOLD_SEQ` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_COLOR_SEQ` | `container_guts.logger.ColorizingStreamHandler.COLOR_SEQ` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_CYAN` | `container_guts.logger.ColorizingStreamHandler.CYAN` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_GREEN` | `container_guts.logger.ColorizingStreamHandler.GREEN` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_RED` | `container_guts.logger.ColorizingStreamHandler.RED` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_RESET_SEQ` | `container_guts.logger.ColorizingStreamHandler.RESET_SEQ` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_WHITE` | `container_guts.logger.ColorizingStreamHandler.WHITE` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_ماجينتا` | `container_guts.logger.ColorizingStreamHandler.MAGENTA` | ثابت |
| `كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_يلو` | `container_guts.logger.ColorizingStreamHandler.YELLOW` | ثابت |
| `كونتينير_جوتس_وتيلس_تيرمينال_PIPE` | `container_guts.utils.terminal.PIPE` | ثابت |
| `كونتينير_جوتس_وتيلس_تيرمينال_ستداوت` | `container_guts.utils.terminal.STDOUT` | ثابت |
