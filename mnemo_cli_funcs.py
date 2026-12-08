"""مولّد تلقائياً — مكتبة mnemo_cli لـ APL.

مكتبة mnemo_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mnemo_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MNEMO_CLI_FUNCS = {
    "منيمو_كلي_بيبيلين_بروسيس_نوتيس": "mnemo_cli.pipeline.process_notes",
    "منيمو_كلي_بيبيلين_جلب_آخر_سيرتش": "mnemo_cli.pipeline.get_last_search",
    "منيمو_كلي_بيبيلين_جلب_إحصاءات": "mnemo_cli.pipeline.get_stats",
    "منيمو_كلي_بيبيلين_جلب_نوتيس": "mnemo_cli.pipeline.get_notes",
    "منيمو_كلي_بيبيلين_ريبويلد_فهرس": "mnemo_cli.pipeline.rebuild_index",
    "منيمو_كلي_بيبيلين_سيرتش_نوتيس": "mnemo_cli.pipeline.search_notes",
    "منيمو_كلي_بيبيلين_يكسبورت_كل_نوتيس": "mnemo_cli.pipeline.export_all_notes",
    "منيمو_كلي_بيبيلين_ينيت_منيمو": "mnemo_cli.pipeline.init_mnemo",
    "منيمو_كلي_ساورسيس_افتح_ابل_نوت": "mnemo_cli.sources.open_apple_note",
    "منيمو_كلي_ساورسيس_افتح_نوت": "mnemo_cli.sources.open_note",
    "منيمو_كلي_ساورسيس_يكسبورت_ابل_نوتيس": "mnemo_cli.sources.export_apple_notes",
    "منيمو_كلي_ساورسيس_يكسبورت_بير_نوتيس": "mnemo_cli.sources.export_bear_notes",
    "منيمو_كلي_ساورسيس_يكسبورت_نوتيس": "mnemo_cli.sources.export_notes",
    "منيمو_كلي_كلي_إحصاءات": "mnemo_cli.cli.stats",
    "منيمو_كلي_كلي_افتح": "mnemo_cli.cli.open",
    "منيمو_كلي_كلي_برينت_إحصاءات": "mnemo_cli.cli.print_stats",
    "منيمو_كلي_كلي_روت": "mnemo_cli.cli.root",
    "منيمو_كلي_كلي_ريبويلد": "mnemo_cli.cli.rebuild",
    "منيمو_كلي_كلي_سيرتش": "mnemo_cli.cli.search",
    "منيمو_كلي_كلي_قائمة": "mnemo_cli.cli.list",
    "منيمو_كلي_كلي_ماك_بروجريس_هاندلير": "mnemo_cli.cli.make_progress_handler",
    "منيمو_كلي_كلي_ماك_سنيبيت": "mnemo_cli.cli.make_snippet",
    "منيمو_كلي_كلي_ينسور_ينيتياليزيد": "mnemo_cli.cli.ensure_initialized",
    "منيمو_كلي_كلي_ينيت": "mnemo_cli.cli.init",
    "منيمو_كلي_مين": "mnemo_cli.main",
    "منيمو_كلي_ينديكسير_بويلد_فهرس": "mnemo_cli.indexer.build_index",
    "منيمو_كلي_ينديكسير_سيرتش_فهرس": "mnemo_cli.indexer.search_index",
    "منيمو_كلي_ينومس_ساورك": "mnemo_cli.enums.Source",
    "منيمو_كلي_ينومس_ساورك_قيم": "mnemo_cli.enums.Source.values",
    "منيمو_كلي_ينومس_لانجواج": "mnemo_cli.enums.Language",
    "منيمو_كلي_ينومس_لانجواج_قيم": "mnemo_cli.enums.Language.values",
}

MNEMO_CLI_CONSTS = {
}

IMPORT_MODULES = ['mnemo_cli', 'mnemo_cli.cli', 'mnemo_cli.enums', 'mnemo_cli.indexer', 'mnemo_cli.pipeline', 'mnemo_cli.sources']
IMPORT_CHECK = r"(?<![\w.])(?:mnemo_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MNEMO_CLI_HELP = [
    "# mnemo_cli - مكتبة mnemo_cli للغة APL",
]

_MNEMO_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mnemo_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MNEMO_CLI_CONSTS:
        return MNEMO_CLI_CONSTS[word]
    if word in MNEMO_CLI_FUNCS:
        return MNEMO_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MNEMO_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MNEMO_CLI_TOKEN.sub(_mnemo_cli_replace, text)
