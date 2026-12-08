"""مولّد تلقائياً — مكتبة container_guts لـ APL.

مكتبة container_guts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية container_guts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTAINER_GUTS_FUNCS = {
    "كونتينير_جوتس_كلينت_جلب_بارسير": "container_guts.client.get_parser",
    "كونتينير_جوتس_كلينت_ديف_مين": "container_guts.client.diff.main",
    "كونتينير_جوتس_كلينت_سيميلار_مين": "container_guts.client.similar.main",
    "كونتينير_جوتس_كلينت_شغّل": "container_guts.client.run",
    "كونتينير_جوتس_كلينت_مانيفيست_مين": "container_guts.client.manifest.main",
    "كونتينير_جوتس_لوجير_أضف_بريفيكس": "container_guts.logger.add_prefix",
    "كونتينير_جوتس_لوجير_سجل_كولورس": "container_guts.logger.LogColors",
    "كونتينير_جوتس_لوجير_سيتوب_لوجير": "container_guts.logger.setup_logger",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير": "container_guts.logger.ColorizingStreamHandler",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_ديكورات": "container_guts.logger.ColorizingStreamHandler.decorate",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_كان_كولور_تي": "container_guts.logger.ColorizingStreamHandler.can_color_tty",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_يميت": "container_guts.logger.ColorizingStreamHandler.emit",
    "كونتينير_جوتس_لوجير_لوجير": "container_guts.logger.Logger",
    "كونتينير_جوتس_لوجير_لوجير_بروجريس": "container_guts.logger.Logger.progress",
    "كونتينير_جوتس_لوجير_لوجير_خطأ": "container_guts.logger.Logger.error",
    "كونتينير_جوتس_لوجير_لوجير_ديبوج": "container_guts.logger.Logger.debug",
    "كونتينير_جوتس_لوجير_لوجير_شيلكمد": "container_guts.logger.Logger.shellcmd",
    "كونتينير_جوتس_لوجير_لوجير_ضبط_تدفق_هاندلير": "container_guts.logger.Logger.set_stream_handler",
    "كونتينير_جوتس_لوجير_لوجير_ضبط_ليفيل": "container_guts.logger.Logger.set_level",
    "كونتينير_جوتس_لوجير_لوجير_كلينوب": "container_guts.logger.Logger.cleanup",
    "كونتينير_جوتس_لوجير_لوجير_لوكاتيون": "container_guts.logger.Logger.location",
    "كونتينير_جوتس_لوجير_لوجير_معلومات": "container_guts.logger.Logger.info",
    "كونتينير_جوتس_لوجير_لوجير_نص_هاندلير": "container_guts.logger.Logger.text_handler",
    "كونتينير_جوتس_لوجير_لوجير_هاندلير": "container_guts.logger.Logger.handler",
    "كونتينير_جوتس_لوجير_لوجير_وارنينج": "container_guts.logger.Logger.warning",
    "كونتينير_جوتس_لوجير_لوجير_يكسيت": "container_guts.logger.Logger.exit",
    "كونتينير_جوتس_لوجير_لوجير_يلو": "container_guts.logger.Logger.yellow",
    "كونتينير_جوتس_لوجير_ونديرلين": "container_guts.logger.underline",
    "كونتينير_جوتس_مين_داتاباس_داتاباس": "container_guts.main.database.Database",
    "كونتينير_جوتس_مين_داتاباس_داتاباس_تكرار_كونتينيرس": "container_guts.main.database.Database.iter_containers",
    "كونتينير_جوتس_مين_داتاباس_داتاباس_ديف": "container_guts.main.database.Database.diff",
    "كونتينير_جوتس_مين_داتاباس_داتاباس_سيميلار": "container_guts.main.database.Database.similar",
    "كونتينير_جوتس_مين_داتاباس_داتاباس_ضبط_داتاباس": "container_guts.main.database.Database.set_database",
    "كونتينير_جوتس_مين_داتاباس_داتاباس_كلون": "container_guts.main.database.Database.clone",
    "كونتينير_جوتس_مين_داتاباس_داتاباس_كلينوب": "container_guts.main.database.Database.cleanup",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور": "container_guts.main.client.ManifestGenerator",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_تراك": "container_guts.main.client.ManifestGenerator.trace",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_جلب_كونتينير": "container_guts.main.client.ManifestGenerator.get_container",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_جلب_مانيفيستس": "container_guts.main.client.ManifestGenerator.get_manifests",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_جلب_ينفيرونمينت_باثس": "container_guts.main.client.ManifestGenerator.get_environment_paths",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_ديف": "container_guts.main.client.ManifestGenerator.diff",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_ساف_مسار": "container_guts.main.client.ManifestGenerator.save_path",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_سيميلار": "container_guts.main.client.ManifestGenerator.similar",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_شغّل": "container_guts.main.client.ManifestGenerator.run",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_يكسبلور_باثس": "container_guts.main.client.ManifestGenerator.explore_paths",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_يكستراكت": "container_guts.main.client.ManifestGenerator.extract",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_يكستراكت_فيليسيستيم": "container_guts.main.client.ManifestGenerator.extract_filesystem",
    "كونتينير_جوتس_مين_كلينت_مانيفيست_جينيراتور_ينيت_كونتينير_تيتش": "container_guts.main.client.ManifestGenerator.init_container_tech",
    "كونتينير_جوتس_مين_كومبات_دوكيرفيل_بارس_دوكيرفيل": "container_guts.main.compat.dockerfile.parse_dockerfile",
    "كونتينير_جوتس_مين_كومبات_دوكيرفيل_بارس_شغّل": "container_guts.main.compat.dockerfile.parse_run",
    "كونتينير_جوتس_مين_كومبات_دوكيرفيل_بارس_فروم": "container_guts.main.compat.dockerfile.parse_from",
    "كونتينير_جوتس_مين_كومبات_دوكيرفيل_بارس_ينف": "container_guts.main.compat.dockerfile.parse_env",
    "كونتينير_جوتس_مين_كومبات_دوكيرفيل_جلب_أساس_يماج_إعداد": "container_guts.main.compat.dockerfile.get_base_image_config",
    "كونتينير_جوتس_مين_كومبات_دوكيرفيل_فورمات_فور_وسي_كومبات": "container_guts.main.compat.dockerfile.format_for_oci_compat",
    "كونتينير_جوتس_مين_كومبات_دوكيرفيل_ينفير_ريكويريمينتس_فروم_يماج_إعداد": "container_guts.main.compat.dockerfile.infer_requirements_from_image_config",
    "كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور": "container_guts.main.compat.client.CompatGenerator",
    "كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_جلب_كونتينير": "container_guts.main.compat.client.CompatGenerator.get_container",
    "كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_جلب_مانيفيستس": "container_guts.main.compat.client.CompatGenerator.get_manifests",
    "كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_جينيرات": "container_guts.main.compat.client.CompatGenerator.generate",
    "كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_ساف_مسار": "container_guts.main.compat.client.CompatGenerator.save_path",
    "كونتينير_جوتس_مين_كومبات_كلينت_كومبات_جينيراتور_ينيت_كونتينير_تيتش": "container_guts.main.compat.client.CompatGenerator.init_container_tech",
    "كونتينير_جوتس_مين_كونتينير_أساس_كونتينير_اسم": "container_guts.main.container.base.ContainerName",
    "كونتينير_جوتس_مين_كونتينير_أساس_كونتينير_اسم_بارس": "container_guts.main.container.base.ContainerName.parse",
    "كونتينير_جوتس_مين_كونتينير_أساس_كونتينير_تيتشنولوجي": "container_guts.main.container.base.ContainerTechnology",
    "كونتينير_جوتس_مين_كونتينير_أساس_كونتينير_تيتشنولوجي_استدعاء": "container_guts.main.container.base.ContainerTechnology.call",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير": "container_guts.main.container.docker.DockerContainer",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_بول": "container_guts.main.container.docker.DockerContainer.pull",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_تاج": "container_guts.main.container.docker.DockerContainer.tag",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_جلب_كونتينير": "container_guts.main.container.docker.DockerContainer.get_container",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_شغّل": "container_guts.main.container.docker.DockerContainer.run",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_شيل": "container_guts.main.container.docker.DockerContainer.shell",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_كلينوب": "container_guts.main.container.docker.DockerContainer.cleanup",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_يكسبورت": "container_guts.main.container.docker.DockerContainer.export",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_يكسيكوت": "container_guts.main.container.docker.DockerContainer.execute",
    "كونتينير_جوتس_مين_كونتينير_دوكير_دوكير_كونتينير_ينسبيكت": "container_guts.main.container.docker.DockerContainer.inspect",
    "كونتينير_جوتس_مين_كونتينير_مزخرف_ينسور_كونتينير": "container_guts.main.container.decorator.ensure_container",
    "كونتينير_جوتس_وتيلس_تيرمينال_جلب_وسيرهوم": "container_guts.utils.terminal.get_userhome",
    "كونتينير_جوتس_وتيلس_تيرمينال_جلب_ينستالدير": "container_guts.utils.terminal.get_installdir",
    "كونتينير_جوتس_وتيلس_تيرمينال_شغّل_كوماند": "container_guts.utils.terminal.run_command",
    "كونتينير_جوتس_وتيلس_تيرمينال_كونفيرم_اكتيون": "container_guts.utils.terminal.confirm_action",
    "كونتينير_جوتس_وتيلس_تيرمينال_ينسور_نو_يكسترا": "container_guts.utils.terminal.ensure_no_extra",
    "كونتينير_جوتس_وتيلس_فيليو_احذف_إلى_أساس": "container_guts.utils.fileio.remove_to_base",
    "كونتينير_جوتس_وتيلس_فيليو_اقرأ_جسون": "container_guts.utils.fileio.read_json",
    "كونتينير_جوتس_وتيلس_فيليو_اقرأ_ملف": "container_guts.utils.fileio.read_file",
    "كونتينير_جوتس_وتيلس_فيليو_اكتب_جسون": "container_guts.utils.fileio.write_json",
    "كونتينير_جوتس_وتيلس_فيليو_اكتب_ملف": "container_guts.utils.fileio.write_file",
    "كونتينير_جوتس_وتيلس_فيليو_برينت_جسون": "container_guts.utils.fileio.print_json",
    "كونتينير_جوتس_وتيلس_فيليو_جلب_تمبدير": "container_guts.utils.fileio.get_tmpdir",
    "كونتينير_جوتس_وتيلس_فيليو_جلب_تمبفيل": "container_guts.utils.fileio.get_tmpfile",
    "كونتينير_جوتس_وتيلس_فيليو_جلب_ملف_هاش": "container_guts.utils.fileio.get_file_hash",
    "كونتينير_جوتس_وتيلس_فيليو_ريكورسيف_جد": "container_guts.utils.fileio.recursive_find",
    "كونتينير_جوتس_وتيلس_فيليو_كان_بي_ديليتيد": "container_guts.utils.fileio.can_be_deleted",
    "كونتينير_جوتس_وتيلس_فيليو_كريتيون_تاريخ": "container_guts.utils.fileio.creation_date",
    "كونتينير_جوتس_وتيلس_فيليو_كوبيفيل": "container_guts.utils.fileio.copyfile",
    "كونتينير_جوتس_وتيلس_فيليو_مكدير_ب": "container_guts.utils.fileio.mkdir_p",
    "كونتينير_جوتس_وتيلس_فيليو_مكديرب": "container_guts.utils.fileio.mkdirp",
}

CONTAINER_GUTS_CONSTS = {
    "كونتينير_جوتس_فيرسيون_EMAIL": "container_guts.version.EMAIL",
    "كونتينير_جوتس_فيرسيون_NAME": "container_guts.version.NAME",
    "كونتينير_جوتس_فيرسيون_اوثور": "container_guts.version.AUTHOR",
    "كونتينير_جوتس_فيرسيون_باكاج_URL": "container_guts.version.PACKAGE_URL",
    "كونتينير_جوتس_فيرسيون_ديسكريبتيون": "container_guts.version.DESCRIPTION",
    "كونتينير_جوتس_فيرسيون_كيوردس": "container_guts.version.KEYWORDS",
    "كونتينير_جوتس_فيرسيون_ليسينس": "container_guts.version.LICENSE",
    "كونتينير_جوتس_لوجير_سجل_كولورس_BOLD": "container_guts.logger.LogColors.BOLD",
    "كونتينير_جوتس_لوجير_سجل_كولورس_ENDC": "container_guts.logger.LogColors.ENDC",
    "كونتينير_جوتس_لوجير_سجل_كولورس_RED": "container_guts.logger.LogColors.RED",
    "كونتينير_جوتس_لوجير_سجل_كولورس_بوربل": "container_guts.logger.LogColors.PURPLE",
    "كونتينير_جوتس_لوجير_سجل_كولورس_وارنينج": "container_guts.logger.LogColors.WARNING",
    "كونتينير_جوتس_لوجير_سجل_كولورس_وكبلوي": "container_guts.logger.LogColors.OKBLUE",
    "كونتينير_جوتس_لوجير_سجل_كولورس_وكجرين": "container_guts.logger.LogColors.OKGREEN",
    "كونتينير_جوتس_لوجير_سجل_كولورس_وكسيان": "container_guts.logger.LogColors.OKCYAN",
    "كونتينير_جوتس_لوجير_سجل_كولورس_ونديرلين": "container_guts.logger.LogColors.UNDERLINE",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_BLACK": "container_guts.logger.ColorizingStreamHandler.BLACK",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_BLUE": "container_guts.logger.ColorizingStreamHandler.BLUE",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_BOLD_SEQ": "container_guts.logger.ColorizingStreamHandler.BOLD_SEQ",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_COLOR_SEQ": "container_guts.logger.ColorizingStreamHandler.COLOR_SEQ",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_CYAN": "container_guts.logger.ColorizingStreamHandler.CYAN",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_GREEN": "container_guts.logger.ColorizingStreamHandler.GREEN",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_RED": "container_guts.logger.ColorizingStreamHandler.RED",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_RESET_SEQ": "container_guts.logger.ColorizingStreamHandler.RESET_SEQ",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_WHITE": "container_guts.logger.ColorizingStreamHandler.WHITE",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_ماجينتا": "container_guts.logger.ColorizingStreamHandler.MAGENTA",
    "كونتينير_جوتس_لوجير_كولوريزينج_تدفق_هاندلير_يلو": "container_guts.logger.ColorizingStreamHandler.YELLOW",
    "كونتينير_جوتس_وتيلس_تيرمينال_PIPE": "container_guts.utils.terminal.PIPE",
    "كونتينير_جوتس_وتيلس_تيرمينال_ستداوت": "container_guts.utils.terminal.STDOUT",
}

IMPORT_MODULES = ['container_guts', 'container_guts.client', 'container_guts.client.diff', 'container_guts.client.manifest', 'container_guts.client.similar', 'container_guts.logger', 'container_guts.main.client', 'container_guts.main.compat.client', 'container_guts.main.compat.dockerfile', 'container_guts.main.container.base', 'container_guts.main.container.decorator', 'container_guts.main.container.docker', 'container_guts.main.database', 'container_guts.utils.fileio', 'container_guts.utils.terminal', 'container_guts.version']
IMPORT_CHECK = r"(?<![\w.])(?:container_guts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTAINER_GUTS_HELP = [
    "# container_guts - مكتبة container_guts للغة APL",
]

_CONTAINER_GUTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _container_guts_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTAINER_GUTS_CONSTS:
        return CONTAINER_GUTS_CONSTS[word]
    if word in CONTAINER_GUTS_FUNCS:
        return CONTAINER_GUTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTAINER_GUTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTAINER_GUTS_TOKEN.sub(_container_guts_replace, text)
