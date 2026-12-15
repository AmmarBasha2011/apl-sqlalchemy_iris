"""مولّد تلقائياً — مكتبة sqlalchemy_iris لـ APL.

مكتبة sqlalchemy_iris للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_iris، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_IRIS_FUNCS = {
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت": "sqlalchemy_iris.base.IRISDialect",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_إنشاء_كونيكت_ارجس": "sqlalchemy_iris.base.IRISDialect.create_connect_args",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_بك_كونسترينت": "sqlalchemy_iris.base.IRISDialect.get_pk_constraint",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_تابل_خيارات": "sqlalchemy_iris.base.IRISDialect.get_table_options",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_تابل_كومينت": "sqlalchemy_iris.base.IRISDialect.get_table_comment",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_تابل_ناميس": "sqlalchemy_iris.base.IRISDialect.get_table_names",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_تيمب_تابل_ناميس": "sqlalchemy_iris.base.IRISDialect.get_temp_table_names",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_ستشيما": "sqlalchemy_iris.base.IRISDialect.get_schema",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_ستشيما_ناميس": "sqlalchemy_iris.base.IRISDialect.get_schema_names",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_عرض_ديفينيتيون": "sqlalchemy_iris.base.IRISDialect.get_view_definition",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_عرض_ناميس": "sqlalchemy_iris.base.IRISDialect.get_view_names",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_فريد_كونسترينتس": "sqlalchemy_iris.base.IRISDialect.get_unique_constraints",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_فوريجن_مفاتيح": "sqlalchemy_iris.base.IRISDialect.get_foreign_keys",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_كولومنس": "sqlalchemy_iris.base.IRISDialect.get_columns",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_مولتي_بك_كونسترينت": "sqlalchemy_iris.base.IRISDialect.get_multi_pk_constraint",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_مولتي_فريد_كونسترينتس": "sqlalchemy_iris.base.IRISDialect.get_multi_unique_constraints",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_مولتي_فوريجن_مفاتيح": "sqlalchemy_iris.base.IRISDialect.get_multi_foreign_keys",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_مولتي_كولومنس": "sqlalchemy_iris.base.IRISDialect.get_multi_columns",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_مولتي_ينديكسيس": "sqlalchemy_iris.base.IRISDialect.get_multi_indexes",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_يسولاتيون_ليفيل": "sqlalchemy_iris.base.IRISDialect.get_isolation_level",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_يسولاتيون_ليفيل_قيم": "sqlalchemy_iris.base.IRISDialect.get_isolation_level_values",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_جلب_ينديكسيس": "sqlalchemy_iris.base.IRISDialect.get_indexes",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دبابي": "sqlalchemy_iris.base.IRISDialect.dbapi",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دو_بداية": "sqlalchemy_iris.base.IRISDialect.do_begin",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دو_بينج": "sqlalchemy_iris.base.IRISDialect.do_ping",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دو_رولباك": "sqlalchemy_iris.base.IRISDialect.do_rollback",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دو_ريليس_سافيبوينت": "sqlalchemy_iris.base.IRISDialect.do_release_savepoint",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دو_سافيبوينت": "sqlalchemy_iris.base.IRISDialect.do_savepoint",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دو_كوميت": "sqlalchemy_iris.base.IRISDialect.do_commit",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دو_يكسيكوت": "sqlalchemy_iris.base.IRISDialect.do_execute",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_دو_يكسيكوتيماني": "sqlalchemy_iris.base.IRISDialect.do_executemany",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_ضبط_يسولاتيون_ليفيل": "sqlalchemy_iris.base.IRISDialect.set_isolation_level",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_عند_كونيكت": "sqlalchemy_iris.base.IRISDialect.on_connect",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_نورماليز_اسم": "sqlalchemy_iris.base.IRISDialect.normalize_name",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_هل_ديسكونيكت": "sqlalchemy_iris.base.IRISDialect.is_disconnect",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_يملك_تابل": "sqlalchemy_iris.base.IRISDialect.has_table",
    "سقلالتشيمي_يريس_أساس_IRIS_دياليكت_ينيتياليز": "sqlalchemy_iris.base.IRISDialect.initialize",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير": "sqlalchemy_iris.base.IRISCompiler",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_ترانسلات_سيليكت_ستروكتور": "sqlalchemy_iris.base.IRISCompiler.translate_select_structure",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_جلب_سيليكت_بريكولومنس": "sqlalchemy_iris.base.IRISCompiler.get_select_precolumns",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_حد_كلاوس": "sqlalchemy_iris.base.IRISCompiler.limit_clause",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فور_حدّث_كلاوس": "sqlalchemy_iris.base.IRISCompiler.for_update_clause",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيتش_كلاوس": "sqlalchemy_iris.base.IRISCompiler.fetch_clause",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_احذف": "sqlalchemy_iris.base.IRISCompiler.visit_delete",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_خطأ": "sqlalchemy_iris.base.IRISCompiler.visit_false",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_ريجيكسب_طابق_وب_بيناري": "sqlalchemy_iris.base.IRISCompiler.visit_regexp_match_op_binary",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_صحيح": "sqlalchemy_iris.base.IRISCompiler.visit_true",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_كاس": "sqlalchemy_iris.base.IRISCompiler.visit_case",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_كونكات_فونك": "sqlalchemy_iris.base.IRISCompiler.visit_concat_func",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_كونكات_وب_بيناري": "sqlalchemy_iris.base.IRISCompiler.visit_concat_op_binary",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_مود_بيناري": "sqlalchemy_iris.base.IRISCompiler.visit_mod_binary",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_نوت_ريجيكسب_طابق_وب_بيناري": "sqlalchemy_iris.base.IRISCompiler.visit_not_regexp_match_op_binary",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_هل_بيناري": "sqlalchemy_iris.base.IRISCompiler.visit_is__binary",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_هل_خطأ_وناري_وبيراتور": "sqlalchemy_iris.base.IRISCompiler.visit_is_false_unary_operator",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_هل_صحيح_وناري_وبيراتور": "sqlalchemy_iris.base.IRISCompiler.visit_is_true_unary_operator",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_هل_نوت_بيناري": "sqlalchemy_iris.base.IRISCompiler.visit_is_not_binary",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_يريسيكساكت_فونك": "sqlalchemy_iris.base.IRISCompiler.visit_irisexact_func",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_يكسيستس_وناري_وبيراتور": "sqlalchemy_iris.base.IRISCompiler.visit_exists_unary_operator",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_فيسيت_يمبتي_ضبط_يكسبر": "sqlalchemy_iris.base.IRISCompiler.visit_empty_set_expr",
    "سقلالتشيمي_يريس_أساس_IRIS_كومبيلير_وردير_حسب_كلاوس": "sqlalchemy_iris.base.IRISCompiler.order_by_clause",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير": "sqlalchemy_iris.base.IRISTypeCompiler",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_BIT": "sqlalchemy_iris.base.IRISTypeCompiler.visit_BIT",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_CHAR": "sqlalchemy_iris.base.IRISTypeCompiler.visit_CHAR",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_NCHAR": "sqlalchemy_iris.base.IRISTypeCompiler.visit_NCHAR",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_TEXT": "sqlalchemy_iris.base.IRISTypeCompiler.visit_TEXT",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_UUID": "sqlalchemy_iris.base.IRISTypeCompiler.visit_UUID",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_بولين": "sqlalchemy_iris.base.IRISTypeCompiler.visit_BOOLEAN",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_تينينت": "sqlalchemy_iris.base.IRISTypeCompiler.visit_TINYINT",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_داوبل": "sqlalchemy_iris.base.IRISTypeCompiler.visit_DOUBLE",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_فارتشار": "sqlalchemy_iris.base.IRISTypeCompiler.visit_VARCHAR",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_لونجفاربيناري": "sqlalchemy_iris.base.IRISTypeCompiler.visit_LONGVARBINARY",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_لونجفارتشار": "sqlalchemy_iris.base.IRISTypeCompiler.visit_LONGVARCHAR",
    "سقلالتشيمي_يريس_أساس_IRIS_نوع_كومبيلير_فيسيت_نفارتشار": "sqlalchemy_iris.base.IRISTypeCompiler.visit_NVARCHAR",
    "سقلالتشيمي_يريس_أساس_IRIS_يدينتيفير_بريبارير": "sqlalchemy_iris.base.IRISIdentifierPreparer",
    "سقلالتشيمي_يريس_أساس_IRIS_يدينتيفير_بريبارير_فورمات_كولومن": "sqlalchemy_iris.base.IRISIdentifierPreparer.format_column",
    "سقلالتشيمي_يريس_أساس_IRIS_يكساكت": "sqlalchemy_iris.base.IRISExact",
    "سقلالتشيمي_يريس_أساس_IRIS_يكسيكوتيون_كونتيكست": "sqlalchemy_iris.base.IRISExecutionContext",
    "سقلالتشيمي_يريس_أساس_IRIS_يكسيكوتيون_كونتيكست_إنشاء_كورسور": "sqlalchemy_iris.base.IRISExecutionContext.create_cursor",
    "سقلالتشيمي_يريس_أساس_IRIS_يكسيكوتيون_كونتيكست_جلب_لاسترويد": "sqlalchemy_iris.base.IRISExecutionContext.get_lastrowid",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير": "sqlalchemy_iris.base.IRISDDLCompiler",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_إنشاء_تابل_كونسترينتس": "sqlalchemy_iris.base.IRISDDLCompiler.create_table_constraints",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_بوست_إنشاء_تابل": "sqlalchemy_iris.base.IRISDDLCompiler.post_create_table",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_جلب_كولومن_سبيسيفيكاتيون": "sqlalchemy_iris.base.IRISDDLCompiler.get_column_specification",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_فيسيت_أسقط_ستشيما": "sqlalchemy_iris.base.IRISDDLCompiler.visit_drop_schema",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_فيسيت_أسقط_فهرس": "sqlalchemy_iris.base.IRISDDLCompiler.visit_drop_index",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_فيسيت_أضف_كونسترينت": "sqlalchemy_iris.base.IRISDDLCompiler.visit_add_constraint",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_فيسيت_إنشاء_ستشيما": "sqlalchemy_iris.base.IRISDDLCompiler.visit_create_schema",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_فيسيت_إنشاء_فهرس": "sqlalchemy_iris.base.IRISDDLCompiler.visit_create_index",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_فيسيت_تشيك_كونسترينت": "sqlalchemy_iris.base.IRISDDLCompiler.visit_check_constraint",
    "سقلالتشيمي_يريس_أساس_يريسدل_كومبيلير_فيسيت_كومبوتيد_كولومن": "sqlalchemy_iris.base.IRISDDLCompiler.visit_computed_column",
    "سقلالتشيمي_يريس_أنواع_BIT": "sqlalchemy_iris.types.BIT",
    "سقلالتشيمي_يريس_أنواع_IRIS_بولين": "sqlalchemy_iris.types.IRISBoolean",
    "سقلالتشيمي_يريس_أنواع_IRIS_بولين_بيند_بروسيسور": "sqlalchemy_iris.types.IRISBoolean.bind_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_بولين_نتيجة_بروسيسور": "sqlalchemy_iris.types.IRISBoolean.result_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_تاريخ": "sqlalchemy_iris.types.IRISDate",
    "سقلالتشيمي_يريس_أنواع_IRIS_تاريخ_بيند_بروسيسور": "sqlalchemy_iris.types.IRISDate.bind_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_تاريخ_ليتيرال_بروسيسور": "sqlalchemy_iris.types.IRISDate.literal_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_تاريخ_نتيجة_بروسيسور": "sqlalchemy_iris.types.IRISDate.result_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_تاريخ_وقت": "sqlalchemy_iris.types.IRISDateTime",
    "سقلالتشيمي_يريس_أنواع_IRIS_تاريخ_وقت_بيند_بروسيسور": "sqlalchemy_iris.types.IRISDateTime.bind_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_تاريخ_وقت_ليتيرال_بروسيسور": "sqlalchemy_iris.types.IRISDateTime.literal_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_تاريخ_وقت_نتيجة_بروسيسور": "sqlalchemy_iris.types.IRISDateTime.result_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_فريد_يدينتيفير": "sqlalchemy_iris.types.IRISUniqueIdentifier",
    "سقلالتشيمي_يريس_أنواع_IRIS_فريد_يدينتيفير_بيند_بروسيسور": "sqlalchemy_iris.types.IRISUniqueIdentifier.bind_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_فريد_يدينتيفير_ليتيرال_بروسيسور": "sqlalchemy_iris.types.IRISUniqueIdentifier.literal_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_فريد_يدينتيفير_نتيجة_بروسيسور": "sqlalchemy_iris.types.IRISUniqueIdentifier.result_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_فيكتور": "sqlalchemy_iris.types.IRISVector",
    "سقلالتشيمي_يريس_أنواع_IRIS_فيكتور_بيند_بروسيسور": "sqlalchemy_iris.types.IRISVector.bind_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_فيكتور_بيند_يكسبريسيون": "sqlalchemy_iris.types.IRISVector.bind_expression",
    "سقلالتشيمي_يريس_أنواع_IRIS_فيكتور_جلب_كول_سبيك": "sqlalchemy_iris.types.IRISVector.get_col_spec",
    "سقلالتشيمي_يريس_أنواع_IRIS_فيكتور_نتيجة_بروسيسور": "sqlalchemy_iris.types.IRISVector.result_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_قائمة_بويلد": "sqlalchemy_iris.types.IRISListBuild",
    "سقلالتشيمي_يريس_أنواع_IRIS_قائمة_بويلد_بيند_بروسيسور": "sqlalchemy_iris.types.IRISListBuild.bind_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_قائمة_بويلد_جلب_كول_سبيك": "sqlalchemy_iris.types.IRISListBuild.get_col_spec",
    "سقلالتشيمي_يريس_أنواع_IRIS_قائمة_بويلد_نتيجة_بروسيسور": "sqlalchemy_iris.types.IRISListBuild.result_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_وقت": "sqlalchemy_iris.types.IRISTime",
    "سقلالتشيمي_يريس_أنواع_IRIS_وقت_بيند_بروسيسور": "sqlalchemy_iris.types.IRISTime.bind_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_وقت_ستامب": "sqlalchemy_iris.types.IRISTimeStamp",
    "سقلالتشيمي_يريس_أنواع_IRIS_وقت_ستامب_بيند_بروسيسور": "sqlalchemy_iris.types.IRISTimeStamp.bind_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_وقت_ستامب_ليتيرال_بروسيسور": "sqlalchemy_iris.types.IRISTimeStamp.literal_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_وقت_ستامب_نتيجة_بروسيسور": "sqlalchemy_iris.types.IRISTimeStamp.result_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_وقت_ليتيرال_بروسيسور": "sqlalchemy_iris.types.IRISTime.literal_processor",
    "سقلالتشيمي_يريس_أنواع_IRIS_وقت_نتيجة_بروسيسور": "sqlalchemy_iris.types.IRISTime.result_processor",
    "سقلالتشيمي_يريس_أنواع_تينينت": "sqlalchemy_iris.types.TINYINT",
    "سقلالتشيمي_يريس_أنواع_داوبل": "sqlalchemy_iris.types.DOUBLE",
    "سقلالتشيمي_يريس_أنواع_لونجفاربيناري": "sqlalchemy_iris.types.LONGVARBINARY",
    "سقلالتشيمي_يريس_أنواع_لونجفارتشار": "sqlalchemy_iris.types.LONGVARCHAR",
    "سقلالتشيمي_يريس_أنواع_ليستبويلد": "sqlalchemy_iris.types.LISTBUILD",
    "سقلالتشيمي_يريس_اليمبيك_IRIS_يمبل": "sqlalchemy_iris.alembic.IRISImpl",
    "سقلالتشيمي_يريس_اليمبيك_IRIS_يمبل_أضف_كونسترينت": "sqlalchemy_iris.alembic.IRISImpl.add_constraint",
    "سقلالتشيمي_يريس_اليمبيك_IRIS_يمبل_التير_كولومن": "sqlalchemy_iris.alembic.IRISImpl.alter_column",
    "سقلالتشيمي_يريس_اليمبيك_IRIS_يمبل_كومبار_سيرفير_افتراضي": "sqlalchemy_iris.alembic.IRISImpl.compare_server_default",
    "سقلالتشيمي_يريس_اليمبيك_IRIS_يمبل_كومبار_نوع": "sqlalchemy_iris.alembic.IRISImpl.compare_type",
    "سقلالتشيمي_يريس_اليمبيك_فيسيت_أسقط_كولومن": "sqlalchemy_iris.alembic.visit_drop_column",
    "سقلالتشيمي_يريس_اليمبيك_فيسيت_رينام_كولومن": "sqlalchemy_iris.alembic.visit_rename_column",
    "سقلالتشيمي_يريس_اليمبيك_فيسيت_كولومن_نوع": "sqlalchemy_iris.alembic.visit_column_type",
    "سقلالتشيمي_يريس_اليمبيك_فيسيت_كولومن_نولابل": "sqlalchemy_iris.alembic.visit_column_nullable",
    "سقلالتشيمي_يريس_ريكويريمينتس_ريكويريمينتس": "sqlalchemy_iris.requirements.Requirements",
    "سقلالتشيمي_يريس_ريكويريمينتس_ريكويريمينتس_جلب_وردير_حسب_كولاتيون": "sqlalchemy_iris.requirements.Requirements.get_order_by_collation",
    "سقلالتشيمي_يريس_ريكويريمينتس_ريكويريمينتس_جلب_يسولاتيون_ليفيلس": "sqlalchemy_iris.requirements.Requirements.get_isolation_levels",
    "سقلالتشيمي_يريس_يريس_IRIS_دياليكت_يريس": "sqlalchemy_iris.iris.IRISDialect_iris",
    "سقلالتشيمي_يريس_يريس_IRIS_دياليكت_يريس_يمبورت_دبابي": "sqlalchemy_iris.iris.IRISDialect_iris.import_dbapi",
    "سقلالتشيمي_يريس_يمبيديد_IRIS_دياليكت_يمب": "sqlalchemy_iris.embedded.IRISDialect_emb",
    "سقلالتشيمي_يريس_يمبيديد_IRIS_دياليكت_يمب_إنشاء_كونيكت_ارجس": "sqlalchemy_iris.embedded.IRISDialect_emb.create_connect_args",
    "سقلالتشيمي_يريس_يمبيديد_IRIS_دياليكت_يمب_جلب_يسولاتيون_ليفيل": "sqlalchemy_iris.embedded.IRISDialect_emb.get_isolation_level",
    "سقلالتشيمي_يريس_يمبيديد_IRIS_دياليكت_يمب_دو_يكسيكوت": "sqlalchemy_iris.embedded.IRISDialect_emb.do_execute",
    "سقلالتشيمي_يريس_يمبيديد_IRIS_دياليكت_يمب_دو_يكسيكوتيماني": "sqlalchemy_iris.embedded.IRISDialect_emb.do_executemany",
    "سقلالتشيمي_يريس_يمبيديد_IRIS_دياليكت_يمب_ضبط_يسولاتيون_ليفيل": "sqlalchemy_iris.embedded.IRISDialect_emb.set_isolation_level",
    "سقلالتشيمي_يريس_يمبيديد_IRIS_دياليكت_يمب_عند_كونيكت": "sqlalchemy_iris.embedded.IRISDialect_emb.on_connect",
    "سقلالتشيمي_يريس_يمبيديد_IRIS_دياليكت_يمب_يمبورت_دبابي": "sqlalchemy_iris.embedded.IRISDialect_emb.import_dbapi",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_IRIS_دياليكت_ينتيرسيستيمس": "sqlalchemy_iris.intersystems.IRISDialect_intersystems",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_IRIS_دياليكت_ينتيرسيستيمس_إنشاء_كونيكت_ارجس": "sqlalchemy_iris.intersystems.IRISDialect_intersystems.create_connect_args",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_IRIS_دياليكت_ينتيرسيستيمس_دو_يكسيكوت": "sqlalchemy_iris.intersystems.IRISDialect_intersystems.do_execute",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_IRIS_دياليكت_ينتيرسيستيمس_دو_يكسيكوتيماني": "sqlalchemy_iris.intersystems.IRISDialect_intersystems.do_executemany",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_IRIS_دياليكت_ينتيرسيستيمس_ضبط_يسولاتيون_ليفيل": "sqlalchemy_iris.intersystems.IRISDialect_intersystems.set_isolation_level",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_IRIS_دياليكت_ينتيرسيستيمس_عند_كونيكت": "sqlalchemy_iris.intersystems.IRISDialect_intersystems.on_connect",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_IRIS_دياليكت_ينتيرسيستيمس_كونيكت": "sqlalchemy_iris.intersystems.IRISDialect_intersystems.connect",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_IRIS_دياليكت_ينتيرسيستيمس_يمبورت_دبابي": "sqlalchemy_iris.intersystems.IRISDialect_intersystems.import_dbapi",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_دبابي_إنشاء_IRIS": "sqlalchemy_iris.intersystems.dbapi.createIRIS",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_دبابي_بيانات_رو": "sqlalchemy_iris.intersystems.dbapi.DataRow",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_دبابي_كورسور": "sqlalchemy_iris.intersystems.dbapi.Cursor",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_دبابي_كونيكت": "sqlalchemy_iris.intersystems.dbapi.connect",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_ريماب_استثناء": "sqlalchemy_iris.intersystems.remap_exception",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_ينتير_سيستيمس_كورسور_فيتش_ستراتيجي": "sqlalchemy_iris.intersystems.InterSystemsCursorFetchStrategy",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_ينتير_سيستيمس_كورسور_فيتش_ستراتيجي_فيتشون": "sqlalchemy_iris.intersystems.InterSystemsCursorFetchStrategy.fetchone",
    "سقلالتشيمي_يريس_ينتيرسيستيمس_ينتير_سيستيمس_يكسيكوتيون_كونتيكست": "sqlalchemy_iris.intersystems.InterSystemsExecutionContext",
    "سقلالتشيمي_يريس_ينفورماتيون_ستشيما_YESNO": "sqlalchemy_iris.information_schema.YESNO",
    "سقلالتشيمي_يريس_ينفورماتيون_ستشيما_YESNO_بروسيس_بيند_بارام": "sqlalchemy_iris.information_schema.YESNO.process_bind_param",
    "سقلالتشيمي_يريس_ينفورماتيون_ستشيما_YESNO_بروسيس_ليتيرال_بارام": "sqlalchemy_iris.information_schema.YESNO.process_literal_param",
    "سقلالتشيمي_يريس_ينفورماتيون_ستشيما_YESNO_بروسيس_نتيجة_قيمة": "sqlalchemy_iris.information_schema.YESNO.process_result_value",
}

SQLALCHEMY_IRIS_CONSTS = {
    "سقلالتشيمي_يريس_أنواع_هورولوج_ترتيبي": "sqlalchemy_iris.types.HOROLOG_ORDINAL",
}

IMPORT_MODULES = ['sqlalchemy_iris', 'sqlalchemy_iris.alembic', 'sqlalchemy_iris.base', 'sqlalchemy_iris.embedded', 'sqlalchemy_iris.information_schema', 'sqlalchemy_iris.intersystems', 'sqlalchemy_iris.intersystems.dbapi', 'sqlalchemy_iris.iris', 'sqlalchemy_iris.requirements', 'sqlalchemy_iris.types']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_iris)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_IRIS_HELP = [
    "# sqlalchemy_iris - مكتبة sqlalchemy_iris للغة APL",
]

_SQLALCHEMY_IRIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_iris_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_IRIS_CONSTS:
        return SQLALCHEMY_IRIS_CONSTS[word]
    if word in SQLALCHEMY_IRIS_FUNCS:
        return SQLALCHEMY_IRIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_IRIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_IRIS_TOKEN.sub(_sqlalchemy_iris_replace, text)
