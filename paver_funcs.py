"""مولّد تلقائياً — مكتبة paver لـ APL.

مكتبة paver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAVER_FUNCS = {
    "بافير_تاسكس_استدعاء_بافيمينت": "paver.tasks.call_pavement",
    "بافير_تاسكس_استهلك_ارجس": "paver.tasks.consume_args",
    "بافير_تاسكس_استهلك_نارجس": "paver.tasks.consume_nargs",
    "بافير_تاسكس_بافيمينت_خطأ": "paver.tasks.PavementError",
    "بافير_تاسكس_بويلد_فيلور": "paver.tasks.BuildFailure",
    "بافير_تاسكس_تاسك": "paver.tasks.Task",
    "بافير_تاسكس_تاسك_2": "paver.tasks.task",
    "بافير_تاسكس_تاسك_بارس_ارجس": "paver.tasks.Task.parse_args",
    "بافير_تاسكس_تاسك_ديسبلي_هيلب": "paver.tasks.Task.display_help",
    "بافير_تاسكس_كمدوبتس": "paver.tasks.cmdopts",
    "بافير_تاسكس_ميغت_استدعاء": "paver.tasks.might_call",
    "بافير_تاسكس_مين": "paver.tasks.main",
    "بافير_تاسكس_نو_اوتو": "paver.tasks.no_auto",
    "بافير_تاسكس_نو_هيلب": "paver.tasks.no_help",
    "بافير_تاسكس_نيدس": "paver.tasks.needs",
    "بافير_تاسكس_ينفيرونمينت": "paver.tasks.Environment",
    "بافير_تاسكس_ينفيرونمينت_استدعاء_تاسك": "paver.tasks.Environment.call_task",
    "بافير_تاسكس_ينفيرونمينت_جلب_تاسك": "paver.tasks.Environment.get_task",
    "بافير_تاسكس_ينفيرونمينت_جلب_تاسكس": "paver.tasks.Environment.get_tasks",
    "بافير_تاسكس_ينفيرونمينت_خطأ": "paver.tasks.Environment.error",
    "بافير_تاسكس_ينفيرونمينت_ديبوج": "paver.tasks.Environment.debug",
    "بافير_تاسكس_ينفيرونمينت_معلومات": "paver.tasks.Environment.info",
    "بافير_جيت_برانتش_تراك_ريموت": "paver.git.branch_track_remote",
    "بافير_جيت_برانتش_تشيكاوت": "paver.git.branch_checkout",
    "بافير_جيت_برانتش_قائمة": "paver.git.branch_list",
    "بافير_جيت_بول": "paver.git.pull",
    "بافير_جيت_كلون": "paver.git.clone",
    "بافير_جيت_لاتيست_تاج": "paver.git.latest_tag",
    "بافير_خيارات_بونتش": "paver.options.Bunch",
    "بافير_خيارات_خيارات_خطأ": "paver.options.OptionsError",
    "بافير_خيارات_ناميسباك": "paver.options.Namespace",
    "بافير_خيارات_ناميسباك_امسح": "paver.options.Namespace.clear",
    "بافير_خيارات_ناميسباك_جلب": "paver.options.Namespace.get",
    "بافير_خيارات_ناميسباك_حدّث": "paver.options.Namespace.update",
    "بافير_خيارات_ناميسباك_سيتدوتيد": "paver.options.Namespace.setdotted",
    "بافير_خيارات_ناميسباك_ضبط_افتراضي": "paver.options.Namespace.setdefault",
    "بافير_خيارات_ناميسباك_وردير": "paver.options.Namespace.order",
    "بافير_دوكتولس_سيكتيونيد_ملف": "paver.doctools.SectionedFile",
    "بافير_دوكتولس_سيكتيونيد_ملف_مفاتيح": "paver.doctools.SectionedFile.keys",
    "بافير_دوكتولس_ينكلودير": "paver.doctools.Includer",
    "بافير_ديبس_مسار_3_تري_والك_وارنينج": "paver.deps.path3.TreeWalkWarning",
    "بافير_ديبس_مسار_3_مسار": "paver.deps.path3.path",
    "بافير_ديبس_مسار_3_مسار_أسطر": "paver.deps.path3.path.lines",
    "بافير_ديبس_مسار_3_مسار_ابسباث": "paver.deps.path3.path.abspath",
    "بافير_ديبس_مسار_3_مسار_احذف": "paver.deps.path3.path.remove",
    "بافير_ديبس_مسار_3_مسار_احذف_ب": "paver.deps.path3.path.remove_p",
    "بافير_ديبس_مسار_3_مسار_افتح": "paver.deps.path3.path.open",
    "بافير_ديبس_مسار_3_مسار_اقرأ_مد_5": "paver.deps.path3.path.read_md5",
    "بافير_ديبس_مسار_3_مسار_اقرأ_هاش": "paver.deps.path3.path.read_hash",
    "بافير_ديبس_مسار_3_مسار_اقرأ_هيكسهاش": "paver.deps.path3.path.read_hexhash",
    "بافير_ديبس_مسار_3_مسار_اكتب_أسطر": "paver.deps.path3.path.write_lines",
    "بافير_ديبس_مسار_3_مسار_اكتب_بايتات": "paver.deps.path3.path.write_bytes",
    "بافير_ديبس_مسار_3_مسار_اكتب_نص": "paver.deps.path3.path.write_text",
    "بافير_ديبس_مسار_3_مسار_اكسيس": "paver.deps.path3.path.access",
    "بافير_ديبس_مسار_3_مسار_انسخ": "paver.deps.path3.path.copy",
    "بافير_ديبس_مسار_3_مسار_انسخ_2": "paver.deps.path3.path.copy2",
    "بافير_ديبس_مسار_3_مسار_باثكونف": "paver.deps.path3.path.pathconf",
    "بافير_ديبس_مسار_3_مسار_باسينام": "paver.deps.path3.path.basename",
    "بافير_ديبس_مسار_3_مسار_بايتات": "paver.deps.path3.path.bytes",
    "بافير_ديبس_مسار_3_مسار_تاوتش": "paver.deps.path3.path.touch",
    "بافير_ديبس_مسار_3_مسار_تشروت": "paver.deps.path3.path.chroot",
    "بافير_ديبس_مسار_3_مسار_تشمود": "paver.deps.path3.path.chmod",
    "بافير_ديبس_مسار_3_مسار_تشون": "paver.deps.path3.path.chown",
    "بافير_ديبس_مسار_3_مسار_جلب_ونير": "paver.deps.path3.path.get_owner",
    "بافير_ديبس_مسار_3_مسار_جلوب": "paver.deps.path3.path.glob",
    "بافير_ديبس_مسار_3_مسار_جوينباث": "paver.deps.path3.path.joinpath",
    "بافير_ديبس_مسار_3_مسار_جيتاتيم": "paver.deps.path3.path.getatime",
    "بافير_ديبس_مسار_3_مسار_جيتسيز": "paver.deps.path3.path.getsize",
    "بافير_ديبس_مسار_3_مسار_جيتكتيم": "paver.deps.path3.path.getctime",
    "بافير_ديبس_مسار_3_مسار_جيتكود": "paver.deps.path3.path.getcwd",
    "بافير_ديبس_مسار_3_مسار_جيتمتيم": "paver.deps.path3.path.getmtime",
    "بافير_ديبس_مسار_3_مسار_حالة": "paver.deps.path3.path.stat",
    "بافير_ديبس_مسار_3_مسار_ديرس": "paver.deps.path3.path.dirs",
    "بافير_ديبس_مسار_3_مسار_ديرنام": "paver.deps.path3.path.dirname",
    "بافير_ديبس_مسار_3_مسار_رمتري": "paver.deps.path3.path.rmtree",
    "بافير_ديبس_مسار_3_مسار_رمتري_ب": "paver.deps.path3.path.rmtree_p",
    "بافير_ديبس_مسار_3_مسار_رمدير": "paver.deps.path3.path.rmdir",
    "بافير_ديبس_مسار_3_مسار_رمدير_ب": "paver.deps.path3.path.rmdir_p",
    "بافير_ديبس_مسار_3_مسار_ريدلينك": "paver.deps.path3.path.readlink",
    "بافير_ديبس_مسار_3_مسار_ريدلينكابس": "paver.deps.path3.path.readlinkabs",
    "بافير_ديبس_مسار_3_مسار_ريلباث": "paver.deps.path3.path.realpath",
    "بافير_ديبس_مسار_3_مسار_ريلباث_2": "paver.deps.path3.path.relpath",
    "بافير_ديبس_مسار_3_مسار_ريلباثتو": "paver.deps.path3.path.relpathto",
    "بافير_ديبس_مسار_3_مسار_ريموفيديرس": "paver.deps.path3.path.removedirs",
    "بافير_ديبس_مسار_3_مسار_ريموفيديرس_ب": "paver.deps.path3.path.removedirs_p",
    "بافير_ديبس_مسار_3_مسار_رينام": "paver.deps.path3.path.rename",
    "بافير_ديبس_مسار_3_مسار_ريناميس": "paver.deps.path3.path.renames",
    "بافير_ديبس_مسار_3_مسار_ساميفيل": "paver.deps.path3.path.samefile",
    "بافير_ديبس_مسار_3_مسار_سبليتال": "paver.deps.path3.path.splitall",
    "بافير_ديبس_مسار_3_مسار_سبليتباث": "paver.deps.path3.path.splitpath",
    "بافير_ديبس_مسار_3_مسار_سبليتدريف": "paver.deps.path3.path.splitdrive",
    "بافير_ديبس_مسار_3_مسار_سبليتيكست": "paver.deps.path3.path.splitext",
    "بافير_ديبس_مسار_3_مسار_ستاتفس": "paver.deps.path3.path.statvfs",
    "بافير_ديبس_مسار_3_مسار_ستريبيكست": "paver.deps.path3.path.stripext",
    "بافير_ديبس_مسار_3_مسار_سيملينك": "paver.deps.path3.path.symlink",
    "بافير_ديبس_مسار_3_مسار_فنماتش": "paver.deps.path3.path.fnmatch",
    "بافير_ديبس_مسار_3_مسار_فيليس": "paver.deps.path3.path.files",
    "بافير_ديبس_مسار_3_مسار_كوبيتري": "paver.deps.path3.path.copytree",
    "بافير_ديبس_مسار_3_مسار_كوبيستات": "paver.deps.path3.path.copystat",
    "بافير_ديبس_مسار_3_مسار_كوبيفيل": "paver.deps.path3.path.copyfile",
    "بافير_ديبس_مسار_3_مسار_كوبيمود": "paver.deps.path3.path.copymode",
    "بافير_ديبس_مسار_3_مسار_لستات": "paver.deps.path3.path.lstat",
    "بافير_ديبس_مسار_3_مسار_ليستدير": "paver.deps.path3.path.listdir",
    "بافير_ديبس_مسار_3_مسار_لينك": "paver.deps.path3.path.link",
    "بافير_ديبس_مسار_3_مسار_ماكيديرس": "paver.deps.path3.path.makedirs",
    "بافير_ديبس_مسار_3_مسار_ماكيديرس_ب": "paver.deps.path3.path.makedirs_p",
    "بافير_ديبس_مسار_3_مسار_مكدير": "paver.deps.path3.path.mkdir",
    "بافير_ديبس_مسار_3_مسار_مكدير_ب": "paver.deps.path3.path.mkdir_p",
    "بافير_ديبس_مسار_3_مسار_موف": "paver.deps.path3.path.move",
    "بافير_ديبس_مسار_3_مسار_نص": "paver.deps.path3.path.text",
    "بافير_ديبس_مسار_3_مسار_نورمباث": "paver.deps.path3.path.normpath",
    "بافير_ديبس_مسار_3_مسار_نورمكاس": "paver.deps.path3.path.normcase",
    "بافير_ديبس_مسار_3_مسار_والك": "paver.deps.path3.path.walk",
    "بافير_ديبس_مسار_3_مسار_والكديرس": "paver.deps.path3.path.walkdirs",
    "بافير_ديبس_مسار_3_مسار_والكفيليس": "paver.deps.path3.path.walkfiles",
    "بافير_ديبس_مسار_3_مسار_وتيم": "paver.deps.path3.path.utime",
    "بافير_ديبس_مسار_3_مسار_ونلينك": "paver.deps.path3.path.unlink",
    "بافير_ديبس_مسار_3_مسار_ونلينك_ب": "paver.deps.path3.path.unlink_p",
    "بافير_ديبس_مسار_3_مسار_يسابس": "paver.deps.path3.path.isabs",
    "بافير_ديبس_مسار_3_مسار_يسدير": "paver.deps.path3.path.isdir",
    "بافير_ديبس_مسار_3_مسار_يسفيل": "paver.deps.path3.path.isfile",
    "بافير_ديبس_مسار_3_مسار_يسلينك": "paver.deps.path3.path.islink",
    "بافير_ديبس_مسار_3_مسار_يسماونت": "paver.deps.path3.path.ismount",
    "بافير_ديبس_مسار_3_مسار_يكسباند": "paver.deps.path3.path.expand",
    "بافير_ديبس_مسار_3_مسار_يكسباندفارس": "paver.deps.path3.path.expandvars",
    "بافير_ديبس_مسار_3_مسار_يكسباندوسير": "paver.deps.path3.path.expanduser",
    "بافير_ديبس_مسار_3_مسار_يكسيستس": "paver.deps.path3.path.exists",
    "بافير_رونتيم_استدعاء_تاسك": "paver.runtime.call_task",
    "بافير_رونتيم_بافير_يمبورت_خطأ": "paver.runtime.PaverImportError",
    "بافير_رونتيم_ريكوير_مفاتيح": "paver.runtime.require_keys",
    "بافير_سش_سكب": "paver.ssh.scp",
    "بافير_سفن_تشيكاوت": "paver.svn.checkout",
    "بافير_سفن_تشيكوب": "paver.svn.checkup",
    "بافير_سفن_حدّث": "paver.svn.update",
    "بافير_سفن_معلومات": "paver.svn.info",
    "بافير_سفن_يكسبورت": "paver.svn.export",
    "بافير_سيتوبوتيلس_جد_باكاج_بيانات": "paver.setuputils.find_package_data",
    "بافير_سيتوبوتيلس_ديستوتيلس_تاسك": "paver.setuputils.DistutilsTask",
    "بافير_سيتوبوتيلس_ديستوتيلس_تاسك_فيندير": "paver.setuputils.DistutilsTaskFinder",
    "بافير_سيتوبوتيلس_ديستوتيلس_تاسك_فيندير_جلب_تاسك": "paver.setuputils.DistutilsTaskFinder.get_task",
    "بافير_سيتوبوتيلس_ديستوتيلس_تاسك_فيندير_جلب_تاسكس": "paver.setuputils.DistutilsTaskFinder.get_tasks",
    "بافير_سيتوبوتيلس_سيتوب": "paver.setuputils.setup",
    "بافير_سيتوبوتيلس_ينستال_ديستوتيلس_تاسكس": "paver.setuputils.install_distutils_tasks",
    "بافير_شيل_ش": "paver.shell.sh",
    "بافير_فيرتوال_فيرتوالينف": "paver.virtual.virtualenv",
    "بافير_كوماند_مين": "paver.command.main",
    "بافير_مسار_بوشد": "paver.path.pushd",
    "بافير_مسار_مسار": "paver.path.path",
    "بافير_مسار_مسار_احذف": "paver.path.path.remove",
    "بافير_مسار_مسار_احذف_ب": "paver.path.path.remove_p",
    "بافير_مسار_مسار_اكتب_أسطر": "paver.path.path.write_lines",
    "بافير_مسار_مسار_اكتب_بايتات": "paver.path.path.write_bytes",
    "بافير_مسار_مسار_اكتب_نص": "paver.path.path.write_text",
    "بافير_مسار_مسار_انسخ": "paver.path.path.copy",
    "بافير_مسار_مسار_انسخ_2": "paver.path.path.copy2",
    "بافير_مسار_مسار_تاوتش": "paver.path.path.touch",
    "بافير_مسار_مسار_تشدير": "paver.path.path.chdir",
    "بافير_مسار_مسار_تشمود": "paver.path.path.chmod",
    "بافير_مسار_مسار_تشون": "paver.path.path.chown",
    "بافير_مسار_مسار_رمتري": "paver.path.path.rmtree",
    "بافير_مسار_مسار_رمتري_ب": "paver.path.path.rmtree_p",
    "بافير_مسار_مسار_رمدير": "paver.path.path.rmdir",
    "بافير_مسار_مسار_رمدير_ب": "paver.path.path.rmdir_p",
    "بافير_مسار_مسار_ريموفيديرس": "paver.path.path.removedirs",
    "بافير_مسار_مسار_ريموفيديرس_ب": "paver.path.path.removedirs_p",
    "بافير_مسار_مسار_رينام": "paver.path.path.rename",
    "بافير_مسار_مسار_ريناميس": "paver.path.path.renames",
    "بافير_مسار_مسار_سيملينك": "paver.path.path.symlink",
    "بافير_مسار_مسار_كوبيتري": "paver.path.path.copytree",
    "بافير_مسار_مسار_كوبيستات": "paver.path.path.copystat",
    "بافير_مسار_مسار_كوبيفيل": "paver.path.path.copyfile",
    "بافير_مسار_مسار_كوبيمود": "paver.path.path.copymode",
    "بافير_مسار_مسار_لينك": "paver.path.path.link",
    "بافير_مسار_مسار_ماكيديرس": "paver.path.path.makedirs",
    "بافير_مسار_مسار_ماكيديرس_ب": "paver.path.path.makedirs_p",
    "بافير_مسار_مسار_مكدير": "paver.path.path.mkdir",
    "بافير_مسار_مسار_مكدير_ب": "paver.path.path.mkdir_p",
    "بافير_مسار_مسار_موف": "paver.path.path.move",
    "بافير_مسار_مسار_وتيم": "paver.path.path.utime",
    "بافير_مسار_مسار_ونلينك": "paver.path.path.unlink",
    "بافير_مسار_مسار_ونلينك_ب": "paver.path.path.unlink_p",
    "بافير_هج_برانتشيس": "paver.hg.branches",
    "بافير_هج_بول": "paver.hg.pull",
    "بافير_هج_حدّث": "paver.hg.update",
    "بافير_هج_كلون": "paver.hg.clone",
    "بافير_هج_لاتيست_تاج": "paver.hg.latest_tag",
    "بافير_يسي_خطأ": "paver.easy.error",
    "بافير_يسي_دري": "paver.easy.dry",
    "بافير_يسي_ديبوج": "paver.easy.debug",
    "بافير_يسي_معلومات": "paver.easy.info",
}

PAVER_CONSTS = {
    "بافير_تاسكس_فيرسيون": "paver.tasks.VERSION",
    "بافير_ديفاولتس_فيرسيون": "paver.defaults.VERSION",
    "بافير_ريليس_فيرسيون": "paver.release.VERSION",
    "بافير_فيرتوال_فيرتوالينف_ميسينج_ERROR": "paver.virtual.VIRTUALENV_MISSING_ERROR",
    "بافير_فيرسيون_فيرسيون": "paver.version.VERSION",
    "بافير_ميسكتاسكس_فيرسيون": "paver.misctasks.VERSION",
}

IMPORT_MODULES = ['paver', 'paver.command', 'paver.defaults', 'paver.deps.path3', 'paver.doctools', 'paver.easy', 'paver.git', 'paver.hg', 'paver.misctasks', 'paver.options', 'paver.path', 'paver.release', 'paver.runtime', 'paver.setuputils', 'paver.shell', 'paver.ssh', 'paver.svn', 'paver.tasks', 'paver.version', 'paver.virtual']
IMPORT_CHECK = r"(?<![\w.])(?:paver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAVER_HELP = [
    "# paver - مكتبة paver للغة APL",
]

_PAVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAVER_CONSTS:
        return PAVER_CONSTS[word]
    if word in PAVER_FUNCS:
        return PAVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAVER_TOKEN.sub(_paver_replace, text)
