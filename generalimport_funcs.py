"""مولّد تلقائياً — مكتبة generalimport لـ APL.

مكتبة examples للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية examples، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GENERALIMPORT_FUNCS = {
    "يكسامبليس_2_تيستس_شوكاس_مي_تيست": "examples.2tests_showcase.MyTest",
    "يكسامبليس_2_تيستس_شوكاس_مي_تيست_تيست_ميسينج_فونك": "examples.2tests_showcase.MyTest.test_missing_func",
    "يكسامبليس_بروبيرتيس_اسك_يكسيت": "examples.properties.ask_exit",
    "يكسامبليس_بروبيرتيس_اسيجن_كالباكس_إلى_كلينت": "examples.properties.assign_callbacks_to_client",
    "يكسامبليس_بروبيرتيس_عند_ديسكونيكت": "examples.properties.on_disconnect",
    "يكسامبليس_بروبيرتيس_عند_سوبسكريب": "examples.properties.on_subscribe",
    "يكسامبليس_بروبيرتيس_عند_كونيكت": "examples.properties.on_connect",
    "يكسامبليس_بروبيرتيس_عند_ميساج": "examples.properties.on_message",
    "يكسامبليس_بروبيرتيس_مين": "examples.properties.main",
    "يكسامبليس_شاريد_سوبسكريبتيونس_اسك_يكسيت": "examples.shared_subscriptions.ask_exit",
    "يكسامبليس_شاريد_سوبسكريبتيونس_اسيجن_كالباكس_إلى_كلينت": "examples.shared_subscriptions.assign_callbacks_to_client",
    "يكسامبليس_شاريد_سوبسكريبتيونس_عند_ديسكونيكت": "examples.shared_subscriptions.on_disconnect",
    "يكسامبليس_شاريد_سوبسكريبتيونس_عند_سوبسكريب": "examples.shared_subscriptions.on_subscribe",
    "يكسامبليس_شاريد_سوبسكريبتيونس_عند_كونيكت": "examples.shared_subscriptions.on_connect",
    "يكسامبليس_شاريد_سوبسكريبتيونس_عند_ميساج": "examples.shared_subscriptions.on_message",
    "يكسامبليس_شاريد_سوبسكريبتيونس_مين": "examples.shared_subscriptions.main",
    "يكسامبليس_وتيلس_بريبار_ينف_جلب_ابي_مفتاح": "examples.utils.prepare_env.get_api_key",
    "يكسامبليس_ويل_ميساج_اسك_يكسيت": "examples.will_message.ask_exit",
    "يكسامبليس_ويل_ميساج_اسيجن_كالباكس_إلى_كلينت": "examples.will_message.assign_callbacks_to_client",
    "يكسامبليس_ويل_ميساج_عند_ديسكونيكت": "examples.will_message.on_disconnect",
    "يكسامبليس_ويل_ميساج_عند_سوبسكريب": "examples.will_message.on_subscribe",
    "يكسامبليس_ويل_ميساج_عند_كونيكت": "examples.will_message.on_connect",
    "يكسامبليس_ويل_ميساج_عند_ميساج": "examples.will_message.on_message",
    "يكسامبليس_ويل_ميساج_مين": "examples.will_message.main",
    "يكسامبليس_يمبورتيرس_اكم_بدف_إلى_نص": "examples.importers.acme.pdf_to_text",
    "يكسامبليس_يمبورتيرس_اكم_يمبورتير": "examples.importers.acme.Importer",
    "يكسامبليس_يمبورتيرس_اكم_يمبورتير_اكاونت": "examples.importers.acme.Importer.account",
    "يكسامبليس_يمبورتيرس_اكم_يمبورتير_تاريخ": "examples.importers.acme.Importer.date",
    "يكسامبليس_يمبورتيرس_اكم_يمبورتير_فيلينام": "examples.importers.acme.Importer.filename",
    "يكسامبليس_يمبورتيرس_اكم_يمبورتير_يدينتيفي": "examples.importers.acme.Importer.identify",
    "يكسامبليس_يمبورتيرس_كسفبانك_يمبورتير": "examples.importers.csvbank.Importer",
    "يكسامبليس_يمبورتيرس_كسفبانك_يمبورتير_فيلينام": "examples.importers.csvbank.Importer.filename",
    "يكسامبليس_يمبورتيرس_كسفبانك_يمبورتير_يدينتيفي": "examples.importers.csvbank.Importer.identify",
    "يكسامبليس_يمبورتيرس_وتراد_يمبورتير": "examples.importers.utrade.Importer",
    "يكسامبليس_يمبورتيرس_وتراد_يمبورتير_اكاونت": "examples.importers.utrade.Importer.account",
    "يكسامبليس_يمبورتيرس_وتراد_يمبورتير_تاريخ": "examples.importers.utrade.Importer.date",
    "يكسامبليس_يمبورتيرس_وتراد_يمبورتير_فيلينام": "examples.importers.utrade.Importer.filename",
    "يكسامبليس_يمبورتيرس_وتراد_يمبورتير_كمب": "examples.importers.utrade.Importer.cmp",
    "يكسامبليس_يمبورتيرس_وتراد_يمبورتير_يدينتيفي": "examples.importers.utrade.Importer.identify",
    "يكسامبليس_يمبورتيرس_وتراد_يمبورتير_يكستراكت": "examples.importers.utrade.Importer.extract",
    "يكسامبليس_يمبورتيرس_وفكس_بارس_وفكس_وقت": "examples.importers.ofx.parse_ofx_time",
    "يكسامبليس_يمبورتيرس_وفكس_بالانك_نوع": "examples.importers.ofx.BalanceType",
    "يكسامبليس_يمبورتيرس_وفكس_بويلد_ترانساكتيون": "examples.importers.ofx.build_transaction",
    "يكسامبليس_يمبورتيرس_وفكس_جد_أقصى_تاريخ": "examples.importers.ofx.find_max_date",
    "يكسامبليس_يمبورتيرس_وفكس_جد_اكتيدس": "examples.importers.ofx.find_acctids",
    "يكسامبليس_يمبورتيرس_وفكس_جد_تشيلد": "examples.importers.ofx.find_child",
    "يكسامبليس_يمبورتيرس_وفكس_جد_ستاتيمينت_ترانساكتيونس": "examples.importers.ofx.find_statement_transactions",
    "يكسامبليس_يمبورتيرس_وفكس_جد_كورينسي": "examples.importers.ofx.find_currency",
    "يكسامبليس_يمبورتيرس_وفكس_يكستراكت": "examples.importers.ofx.extract",
    "يكسامبليس_يمبورتيرس_وفكس_يمبورتير": "examples.importers.ofx.Importer",
    "يكسامبليس_يمبورتيرس_وفكس_يمبورتير_اكاونت": "examples.importers.ofx.Importer.account",
    "يكسامبليس_يمبورتيرس_وفكس_يمبورتير_تاريخ": "examples.importers.ofx.Importer.date",
    "يكسامبليس_يمبورتيرس_وفكس_يمبورتير_فيلينام": "examples.importers.ofx.Importer.filename",
    "يكسامبليس_يمبورتيرس_وفكس_يمبورتير_يدينتيفي": "examples.importers.ofx.Importer.identify",
    "يكسامبليس_يمبورتيرس_وفكس_يمبورتير_يكستراكت": "examples.importers.ofx.Importer.extract",
}

GENERALIMPORT_CONSTS = {
}

IMPORT_MODULES = ['examples', 'examples.2tests_showcase', 'examples.importers.acme', 'examples.importers.csvbank', 'examples.importers.ofx', 'examples.importers.utrade', 'examples.properties', 'examples.shared_subscriptions', 'examples.utils.prepare_env', 'examples.will_message']
IMPORT_CHECK = r"(?<![\w.])(?:examples)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GENERALIMPORT_HELP = [
    "# generalimport - مكتبة examples للغة APL",
]

_GENERALIMPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _generalimport_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GENERALIMPORT_CONSTS:
        return GENERALIMPORT_CONSTS[word]
    if word in GENERALIMPORT_FUNCS:
        return GENERALIMPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GENERALIMPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GENERALIMPORT_TOKEN.sub(_generalimport_replace, text)
