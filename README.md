Last updated: 2026-12-06

# مكتبة paver للغة APL

مكتبة paver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `paver`.

## التثبيت

```
عمار مكتبة تحميل paver
```

أو من داخل مشروعك:

```apl
استورد paver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `paver`، فلازم تكون متسطبة:

```
pip install Paver
```

## الكلمات اللي بتضيفها

**196 عنصراً عربياً** (الدوال: 190، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بافير_تاسكس_استدعاء_بافيمينت` | `paver.tasks.call_pavement` | دالة |
| `بافير_تاسكس_استهلك_ارجس` | `paver.tasks.consume_args` | دالة |
| `بافير_تاسكس_استهلك_نارجس` | `paver.tasks.consume_nargs` | دالة |
| `بافير_تاسكس_بافيمينت_خطأ` | `paver.tasks.PavementError` | دالة |
| `بافير_تاسكس_بويلد_فيلور` | `paver.tasks.BuildFailure` | دالة |
| `بافير_تاسكس_تاسك` | `paver.tasks.Task` | دالة |
| `بافير_تاسكس_تاسك_2` | `paver.tasks.task` | دالة |
| `بافير_تاسكس_تاسك_بارس_ارجس` | `paver.tasks.Task.parse_args` | دالة |
| `بافير_تاسكس_تاسك_ديسبلي_هيلب` | `paver.tasks.Task.display_help` | دالة |
| `بافير_تاسكس_كمدوبتس` | `paver.tasks.cmdopts` | دالة |
| `بافير_تاسكس_ميغت_استدعاء` | `paver.tasks.might_call` | دالة |
| `بافير_تاسكس_مين` | `paver.tasks.main` | دالة |
| `بافير_تاسكس_نو_اوتو` | `paver.tasks.no_auto` | دالة |
| `بافير_تاسكس_نو_هيلب` | `paver.tasks.no_help` | دالة |
| `بافير_تاسكس_نيدس` | `paver.tasks.needs` | دالة |
| `بافير_تاسكس_ينفيرونمينت` | `paver.tasks.Environment` | دالة |
| `بافير_تاسكس_ينفيرونمينت_استدعاء_تاسك` | `paver.tasks.Environment.call_task` | دالة |
| `بافير_تاسكس_ينفيرونمينت_جلب_تاسك` | `paver.tasks.Environment.get_task` | دالة |
| `بافير_تاسكس_ينفيرونمينت_جلب_تاسكس` | `paver.tasks.Environment.get_tasks` | دالة |
| `بافير_تاسكس_ينفيرونمينت_خطأ` | `paver.tasks.Environment.error` | دالة |
| `بافير_تاسكس_ينفيرونمينت_ديبوج` | `paver.tasks.Environment.debug` | دالة |
| `بافير_تاسكس_ينفيرونمينت_معلومات` | `paver.tasks.Environment.info` | دالة |
| `بافير_جيت_برانتش_تراك_ريموت` | `paver.git.branch_track_remote` | دالة |
| `بافير_جيت_برانتش_تشيكاوت` | `paver.git.branch_checkout` | دالة |
| `بافير_جيت_برانتش_قائمة` | `paver.git.branch_list` | دالة |
| `بافير_جيت_بول` | `paver.git.pull` | دالة |
| `بافير_جيت_كلون` | `paver.git.clone` | دالة |
| `بافير_جيت_لاتيست_تاج` | `paver.git.latest_tag` | دالة |
| `بافير_خيارات_بونتش` | `paver.options.Bunch` | دالة |
| `بافير_خيارات_خيارات_خطأ` | `paver.options.OptionsError` | دالة |
| `بافير_خيارات_ناميسباك` | `paver.options.Namespace` | دالة |
| `بافير_خيارات_ناميسباك_امسح` | `paver.options.Namespace.clear` | دالة |
| `بافير_خيارات_ناميسباك_جلب` | `paver.options.Namespace.get` | دالة |
| `بافير_خيارات_ناميسباك_حدّث` | `paver.options.Namespace.update` | دالة |
| `بافير_خيارات_ناميسباك_سيتدوتيد` | `paver.options.Namespace.setdotted` | دالة |
| `بافير_خيارات_ناميسباك_ضبط_افتراضي` | `paver.options.Namespace.setdefault` | دالة |
| `بافير_خيارات_ناميسباك_وردير` | `paver.options.Namespace.order` | دالة |
| `بافير_دوكتولس_سيكتيونيد_ملف` | `paver.doctools.SectionedFile` | دالة |
| `بافير_دوكتولس_سيكتيونيد_ملف_مفاتيح` | `paver.doctools.SectionedFile.keys` | دالة |
| `بافير_دوكتولس_ينكلودير` | `paver.doctools.Includer` | دالة |
| `بافير_ديبس_مسار_3_تري_والك_وارنينج` | `paver.deps.path3.TreeWalkWarning` | دالة |
| `بافير_ديبس_مسار_3_مسار` | `paver.deps.path3.path` | دالة |
| `بافير_ديبس_مسار_3_مسار_أسطر` | `paver.deps.path3.path.lines` | دالة |
| `بافير_ديبس_مسار_3_مسار_ابسباث` | `paver.deps.path3.path.abspath` | دالة |
| `بافير_ديبس_مسار_3_مسار_احذف` | `paver.deps.path3.path.remove` | دالة |
| `بافير_ديبس_مسار_3_مسار_احذف_ب` | `paver.deps.path3.path.remove_p` | دالة |
| `بافير_ديبس_مسار_3_مسار_افتح` | `paver.deps.path3.path.open` | دالة |
| `بافير_ديبس_مسار_3_مسار_اقرأ_مد_5` | `paver.deps.path3.path.read_md5` | دالة |
| `بافير_ديبس_مسار_3_مسار_اقرأ_هاش` | `paver.deps.path3.path.read_hash` | دالة |
| `بافير_ديبس_مسار_3_مسار_اقرأ_هيكسهاش` | `paver.deps.path3.path.read_hexhash` | دالة |
| `بافير_ديبس_مسار_3_مسار_اكتب_أسطر` | `paver.deps.path3.path.write_lines` | دالة |
| `بافير_ديبس_مسار_3_مسار_اكتب_بايتات` | `paver.deps.path3.path.write_bytes` | دالة |
| `بافير_ديبس_مسار_3_مسار_اكتب_نص` | `paver.deps.path3.path.write_text` | دالة |
| `بافير_ديبس_مسار_3_مسار_اكسيس` | `paver.deps.path3.path.access` | دالة |
| `بافير_ديبس_مسار_3_مسار_انسخ` | `paver.deps.path3.path.copy` | دالة |
| `بافير_ديبس_مسار_3_مسار_انسخ_2` | `paver.deps.path3.path.copy2` | دالة |
| `بافير_ديبس_مسار_3_مسار_باثكونف` | `paver.deps.path3.path.pathconf` | دالة |
| `بافير_ديبس_مسار_3_مسار_باسينام` | `paver.deps.path3.path.basename` | دالة |
| `بافير_ديبس_مسار_3_مسار_بايتات` | `paver.deps.path3.path.bytes` | دالة |
| `بافير_ديبس_مسار_3_مسار_تاوتش` | `paver.deps.path3.path.touch` | دالة |
| `بافير_ديبس_مسار_3_مسار_تشروت` | `paver.deps.path3.path.chroot` | دالة |
| `بافير_ديبس_مسار_3_مسار_تشمود` | `paver.deps.path3.path.chmod` | دالة |
| `بافير_ديبس_مسار_3_مسار_تشون` | `paver.deps.path3.path.chown` | دالة |
| `بافير_ديبس_مسار_3_مسار_جلب_ونير` | `paver.deps.path3.path.get_owner` | دالة |
| `بافير_ديبس_مسار_3_مسار_جلوب` | `paver.deps.path3.path.glob` | دالة |
| `بافير_ديبس_مسار_3_مسار_جوينباث` | `paver.deps.path3.path.joinpath` | دالة |
| `بافير_ديبس_مسار_3_مسار_جيتاتيم` | `paver.deps.path3.path.getatime` | دالة |
| `بافير_ديبس_مسار_3_مسار_جيتسيز` | `paver.deps.path3.path.getsize` | دالة |
| `بافير_ديبس_مسار_3_مسار_جيتكتيم` | `paver.deps.path3.path.getctime` | دالة |
| `بافير_ديبس_مسار_3_مسار_جيتكود` | `paver.deps.path3.path.getcwd` | دالة |
| `بافير_ديبس_مسار_3_مسار_جيتمتيم` | `paver.deps.path3.path.getmtime` | دالة |
| `بافير_ديبس_مسار_3_مسار_حالة` | `paver.deps.path3.path.stat` | دالة |
| `بافير_ديبس_مسار_3_مسار_ديرس` | `paver.deps.path3.path.dirs` | دالة |
| `بافير_ديبس_مسار_3_مسار_ديرنام` | `paver.deps.path3.path.dirname` | دالة |
| `بافير_ديبس_مسار_3_مسار_رمتري` | `paver.deps.path3.path.rmtree` | دالة |
| `بافير_ديبس_مسار_3_مسار_رمتري_ب` | `paver.deps.path3.path.rmtree_p` | دالة |
| `بافير_ديبس_مسار_3_مسار_رمدير` | `paver.deps.path3.path.rmdir` | دالة |
| `بافير_ديبس_مسار_3_مسار_رمدير_ب` | `paver.deps.path3.path.rmdir_p` | دالة |
| `بافير_ديبس_مسار_3_مسار_ريدلينك` | `paver.deps.path3.path.readlink` | دالة |
| `بافير_ديبس_مسار_3_مسار_ريدلينكابس` | `paver.deps.path3.path.readlinkabs` | دالة |
| `بافير_ديبس_مسار_3_مسار_ريلباث` | `paver.deps.path3.path.realpath` | دالة |
| `بافير_ديبس_مسار_3_مسار_ريلباث_2` | `paver.deps.path3.path.relpath` | دالة |
| `بافير_ديبس_مسار_3_مسار_ريلباثتو` | `paver.deps.path3.path.relpathto` | دالة |
| `بافير_ديبس_مسار_3_مسار_ريموفيديرس` | `paver.deps.path3.path.removedirs` | دالة |
| `بافير_ديبس_مسار_3_مسار_ريموفيديرس_ب` | `paver.deps.path3.path.removedirs_p` | دالة |
| `بافير_ديبس_مسار_3_مسار_رينام` | `paver.deps.path3.path.rename` | دالة |
| `بافير_ديبس_مسار_3_مسار_ريناميس` | `paver.deps.path3.path.renames` | دالة |
| `بافير_ديبس_مسار_3_مسار_ساميفيل` | `paver.deps.path3.path.samefile` | دالة |
| `بافير_ديبس_مسار_3_مسار_سبليتال` | `paver.deps.path3.path.splitall` | دالة |
| `بافير_ديبس_مسار_3_مسار_سبليتباث` | `paver.deps.path3.path.splitpath` | دالة |
| `بافير_ديبس_مسار_3_مسار_سبليتدريف` | `paver.deps.path3.path.splitdrive` | دالة |
| `بافير_ديبس_مسار_3_مسار_سبليتيكست` | `paver.deps.path3.path.splitext` | دالة |
| `بافير_ديبس_مسار_3_مسار_ستاتفس` | `paver.deps.path3.path.statvfs` | دالة |
| `بافير_ديبس_مسار_3_مسار_ستريبيكست` | `paver.deps.path3.path.stripext` | دالة |
| `بافير_ديبس_مسار_3_مسار_سيملينك` | `paver.deps.path3.path.symlink` | دالة |
| `بافير_ديبس_مسار_3_مسار_فنماتش` | `paver.deps.path3.path.fnmatch` | دالة |
| `بافير_ديبس_مسار_3_مسار_فيليس` | `paver.deps.path3.path.files` | دالة |
| `بافير_ديبس_مسار_3_مسار_كوبيتري` | `paver.deps.path3.path.copytree` | دالة |
| `بافير_ديبس_مسار_3_مسار_كوبيستات` | `paver.deps.path3.path.copystat` | دالة |
| `بافير_ديبس_مسار_3_مسار_كوبيفيل` | `paver.deps.path3.path.copyfile` | دالة |
| `بافير_ديبس_مسار_3_مسار_كوبيمود` | `paver.deps.path3.path.copymode` | دالة |
| `بافير_ديبس_مسار_3_مسار_لستات` | `paver.deps.path3.path.lstat` | دالة |
| `بافير_ديبس_مسار_3_مسار_ليستدير` | `paver.deps.path3.path.listdir` | دالة |
| `بافير_ديبس_مسار_3_مسار_لينك` | `paver.deps.path3.path.link` | دالة |
| `بافير_ديبس_مسار_3_مسار_ماكيديرس` | `paver.deps.path3.path.makedirs` | دالة |
| `بافير_ديبس_مسار_3_مسار_ماكيديرس_ب` | `paver.deps.path3.path.makedirs_p` | دالة |
| `بافير_ديبس_مسار_3_مسار_مكدير` | `paver.deps.path3.path.mkdir` | دالة |
| `بافير_ديبس_مسار_3_مسار_مكدير_ب` | `paver.deps.path3.path.mkdir_p` | دالة |
| `بافير_ديبس_مسار_3_مسار_موف` | `paver.deps.path3.path.move` | دالة |
| `بافير_ديبس_مسار_3_مسار_نص` | `paver.deps.path3.path.text` | دالة |
| `بافير_ديبس_مسار_3_مسار_نورمباث` | `paver.deps.path3.path.normpath` | دالة |
| `بافير_ديبس_مسار_3_مسار_نورمكاس` | `paver.deps.path3.path.normcase` | دالة |
| `بافير_ديبس_مسار_3_مسار_والك` | `paver.deps.path3.path.walk` | دالة |
| `بافير_ديبس_مسار_3_مسار_والكديرس` | `paver.deps.path3.path.walkdirs` | دالة |
| `بافير_ديبس_مسار_3_مسار_والكفيليس` | `paver.deps.path3.path.walkfiles` | دالة |
| `بافير_ديبس_مسار_3_مسار_وتيم` | `paver.deps.path3.path.utime` | دالة |
| `بافير_ديبس_مسار_3_مسار_ونلينك` | `paver.deps.path3.path.unlink` | دالة |
| `بافير_ديبس_مسار_3_مسار_ونلينك_ب` | `paver.deps.path3.path.unlink_p` | دالة |
| `بافير_ديبس_مسار_3_مسار_يسابس` | `paver.deps.path3.path.isabs` | دالة |
| `بافير_ديبس_مسار_3_مسار_يسدير` | `paver.deps.path3.path.isdir` | دالة |
| `بافير_ديبس_مسار_3_مسار_يسفيل` | `paver.deps.path3.path.isfile` | دالة |
| `بافير_ديبس_مسار_3_مسار_يسلينك` | `paver.deps.path3.path.islink` | دالة |
| `بافير_ديبس_مسار_3_مسار_يسماونت` | `paver.deps.path3.path.ismount` | دالة |
| `بافير_ديبس_مسار_3_مسار_يكسباند` | `paver.deps.path3.path.expand` | دالة |
| `بافير_ديبس_مسار_3_مسار_يكسباندفارس` | `paver.deps.path3.path.expandvars` | دالة |
| `بافير_ديبس_مسار_3_مسار_يكسباندوسير` | `paver.deps.path3.path.expanduser` | دالة |
| `بافير_ديبس_مسار_3_مسار_يكسيستس` | `paver.deps.path3.path.exists` | دالة |
| `بافير_رونتيم_استدعاء_تاسك` | `paver.runtime.call_task` | دالة |
| `بافير_رونتيم_بافير_يمبورت_خطأ` | `paver.runtime.PaverImportError` | دالة |
| `بافير_رونتيم_ريكوير_مفاتيح` | `paver.runtime.require_keys` | دالة |
| `بافير_سش_سكب` | `paver.ssh.scp` | دالة |
| `بافير_سفن_تشيكاوت` | `paver.svn.checkout` | دالة |
| `بافير_سفن_تشيكوب` | `paver.svn.checkup` | دالة |
| `بافير_سفن_حدّث` | `paver.svn.update` | دالة |
| `بافير_سفن_معلومات` | `paver.svn.info` | دالة |
| `بافير_سفن_يكسبورت` | `paver.svn.export` | دالة |
| `بافير_سيتوبوتيلس_جد_باكاج_بيانات` | `paver.setuputils.find_package_data` | دالة |
| `بافير_سيتوبوتيلس_ديستوتيلس_تاسك` | `paver.setuputils.DistutilsTask` | دالة |
| `بافير_سيتوبوتيلس_ديستوتيلس_تاسك_فيندير` | `paver.setuputils.DistutilsTaskFinder` | دالة |
| `بافير_سيتوبوتيلس_ديستوتيلس_تاسك_فيندير_جلب_تاسك` | `paver.setuputils.DistutilsTaskFinder.get_task` | دالة |
| `بافير_سيتوبوتيلس_ديستوتيلس_تاسك_فيندير_جلب_تاسكس` | `paver.setuputils.DistutilsTaskFinder.get_tasks` | دالة |
| `بافير_سيتوبوتيلس_سيتوب` | `paver.setuputils.setup` | دالة |
| `بافير_سيتوبوتيلس_ينستال_ديستوتيلس_تاسكس` | `paver.setuputils.install_distutils_tasks` | دالة |
| `بافير_شيل_ش` | `paver.shell.sh` | دالة |
| `بافير_فيرتوال_فيرتوالينف` | `paver.virtual.virtualenv` | دالة |
| `بافير_كوماند_مين` | `paver.command.main` | دالة |
| `بافير_مسار_بوشد` | `paver.path.pushd` | دالة |
| `بافير_مسار_مسار` | `paver.path.path` | دالة |
| `بافير_مسار_مسار_احذف` | `paver.path.path.remove` | دالة |
| `بافير_مسار_مسار_احذف_ب` | `paver.path.path.remove_p` | دالة |
| `بافير_مسار_مسار_اكتب_أسطر` | `paver.path.path.write_lines` | دالة |
| `بافير_مسار_مسار_اكتب_بايتات` | `paver.path.path.write_bytes` | دالة |
| `بافير_مسار_مسار_اكتب_نص` | `paver.path.path.write_text` | دالة |
| `بافير_مسار_مسار_انسخ` | `paver.path.path.copy` | دالة |
| `بافير_مسار_مسار_انسخ_2` | `paver.path.path.copy2` | دالة |
| `بافير_مسار_مسار_تاوتش` | `paver.path.path.touch` | دالة |
| `بافير_مسار_مسار_تشدير` | `paver.path.path.chdir` | دالة |
| `بافير_مسار_مسار_تشمود` | `paver.path.path.chmod` | دالة |
| `بافير_مسار_مسار_تشون` | `paver.path.path.chown` | دالة |
| `بافير_مسار_مسار_رمتري` | `paver.path.path.rmtree` | دالة |
| `بافير_مسار_مسار_رمتري_ب` | `paver.path.path.rmtree_p` | دالة |
| `بافير_مسار_مسار_رمدير` | `paver.path.path.rmdir` | دالة |
| `بافير_مسار_مسار_رمدير_ب` | `paver.path.path.rmdir_p` | دالة |
| `بافير_مسار_مسار_ريموفيديرس` | `paver.path.path.removedirs` | دالة |
| `بافير_مسار_مسار_ريموفيديرس_ب` | `paver.path.path.removedirs_p` | دالة |
| `بافير_مسار_مسار_رينام` | `paver.path.path.rename` | دالة |
| `بافير_مسار_مسار_ريناميس` | `paver.path.path.renames` | دالة |
| `بافير_مسار_مسار_سيملينك` | `paver.path.path.symlink` | دالة |
| `بافير_مسار_مسار_كوبيتري` | `paver.path.path.copytree` | دالة |
| `بافير_مسار_مسار_كوبيستات` | `paver.path.path.copystat` | دالة |
| `بافير_مسار_مسار_كوبيفيل` | `paver.path.path.copyfile` | دالة |
| `بافير_مسار_مسار_كوبيمود` | `paver.path.path.copymode` | دالة |
| `بافير_مسار_مسار_لينك` | `paver.path.path.link` | دالة |
| `بافير_مسار_مسار_ماكيديرس` | `paver.path.path.makedirs` | دالة |
| `بافير_مسار_مسار_ماكيديرس_ب` | `paver.path.path.makedirs_p` | دالة |
| `بافير_مسار_مسار_مكدير` | `paver.path.path.mkdir` | دالة |
| `بافير_مسار_مسار_مكدير_ب` | `paver.path.path.mkdir_p` | دالة |
| `بافير_مسار_مسار_موف` | `paver.path.path.move` | دالة |
| `بافير_مسار_مسار_وتيم` | `paver.path.path.utime` | دالة |
| `بافير_مسار_مسار_ونلينك` | `paver.path.path.unlink` | دالة |
| `بافير_مسار_مسار_ونلينك_ب` | `paver.path.path.unlink_p` | دالة |
| `بافير_هج_برانتشيس` | `paver.hg.branches` | دالة |
| `بافير_هج_بول` | `paver.hg.pull` | دالة |
| `بافير_هج_حدّث` | `paver.hg.update` | دالة |
| `بافير_هج_كلون` | `paver.hg.clone` | دالة |
| `بافير_هج_لاتيست_تاج` | `paver.hg.latest_tag` | دالة |
| `بافير_يسي_خطأ` | `paver.easy.error` | دالة |
| `بافير_يسي_دري` | `paver.easy.dry` | دالة |
| `بافير_يسي_ديبوج` | `paver.easy.debug` | دالة |
| `بافير_يسي_معلومات` | `paver.easy.info` | دالة |
| `بافير_تاسكس_فيرسيون` | `paver.tasks.VERSION` | ثابت |
| `بافير_ديفاولتس_فيرسيون` | `paver.defaults.VERSION` | ثابت |
| `بافير_ريليس_فيرسيون` | `paver.release.VERSION` | ثابت |
| `بافير_فيرتوال_فيرتوالينف_ميسينج_ERROR` | `paver.virtual.VIRTUALENV_MISSING_ERROR` | ثابت |
| `بافير_فيرسيون_فيرسيون` | `paver.version.VERSION` | ثابت |
| `بافير_ميسكتاسكس_فيرسيون` | `paver.misctasks.VERSION` | ثابت |
