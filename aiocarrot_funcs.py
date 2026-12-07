"""مولّد تلقائياً — مكتبة aiocarrot لـ APL.

مكتبة aiocarrot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiocarrot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOCARROT_FUNCS = {
    "يوكاروت_ستشيدولير_أنواع_تاسك": "aiocarrot.scheduler.types.Task",
    "يوكاروت_ستشيدولير_أنواع_تاسك_شغّل": "aiocarrot.scheduler.types.Task.run",
    "يوكاروت_ستشيدولير_أنواع_تاسك_هل_دوي": "aiocarrot.scheduler.types.Task.is_due",
    "يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير": "aiocarrot.scheduler.scheduler.Scheduler",
    "يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_أضف_تاسك": "aiocarrot.scheduler.scheduler.Scheduler.add_task",
    "يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_إيقاف": "aiocarrot.scheduler.scheduler.Scheduler.stop",
    "يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_امسح": "aiocarrot.scheduler.scheduler.Scheduler.clear",
    "يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_بدء": "aiocarrot.scheduler.scheduler.Scheduler.start",
    "يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_ريلود": "aiocarrot.scheduler.scheduler.Scheduler.reload",
    "يوكاروت_كاروت_كاروت": "aiocarrot.carrot.Carrot",
    "يوكاروت_كاروت_كاروت_سيتوب_كونسومير": "aiocarrot.carrot.Carrot.setup_consumer",
    "يوكاروت_كاروت_كاروت_سيند": "aiocarrot.carrot.Carrot.send",
    "يوكاروت_كاروت_كاروت_شغّل": "aiocarrot.carrot.Carrot.run",
    "يوكاروت_كاروت_كاروت_شوتدون": "aiocarrot.carrot.Carrot.shutdown",
    "يوكاروت_كونسومير_أنواع_ديبيندانت": "aiocarrot.consumer.types.Dependant",
    "يوكاروت_كونسومير_أنواع_فيلد": "aiocarrot.consumer.types.Field",
    "يوكاروت_كونسومير_أنواع_فيلد_فاليدات": "aiocarrot.consumer.types.Field.validate",
    "يوكاروت_كونسومير_أنواع_ميساج": "aiocarrot.consumer.types.Message",
    "يوكاروت_كونسومير_كونسومير_كونسومير": "aiocarrot.consumer.consumer.Consumer",
    "يوكاروت_كونسومير_كونسومير_كونسومير_إنشاء_ميساج": "aiocarrot.consumer.consumer.Consumer.create_message",
    "يوكاروت_كونسومير_كونسومير_كونسومير_تضمين_كونسومير": "aiocarrot.consumer.consumer.Consumer.include_consumer",
    "يوكاروت_كونسومير_كونسومير_كونسومير_عند_ميساج": "aiocarrot.consumer.consumer.Consumer.on_message",
    "يوكاروت_كونسومير_كونسومير_كونسومير_ميساج": "aiocarrot.consumer.consumer.Consumer.message",
    "يوكاروت_كونسومير_كونسومير_مجرد_كونسومير": "aiocarrot.consumer.consumer.AbstractConsumer",
    "يوكاروت_كونسومير_كونسومير_مجرد_كونسومير_إنشاء_ميساج": "aiocarrot.consumer.consumer.AbstractConsumer.create_message",
    "يوكاروت_كونسومير_كونسومير_مجرد_كونسومير_عند_ميساج": "aiocarrot.consumer.consumer.AbstractConsumer.on_message",
    "يوكاروت_كونسومير_كونسومير_مجرد_كونسومير_ميساج": "aiocarrot.consumer.consumer.AbstractConsumer.message",
    "يوكاروت_كونسومير_وتيلس_جلب_بارام_فيلد": "aiocarrot.consumer.utils.get_param_field",
    "يوكاروت_كونسومير_وتيلس_جلب_ديبيندانت": "aiocarrot.consumer.utils.get_dependant",
    "يوكاروت_كونسومير_وتيلس_لاشيء_بارام_رتّب": "aiocarrot.consumer.utils.none_param_sort",
    "يوكاروت_يكسيبتيونس_كاروت_خطأ": "aiocarrot.exceptions.CarrotError",
    "يوكاروت_يكسيبتيونس_ميساج_يكسيستس_خطأ": "aiocarrot.exceptions.MessageExistsError",
}

AIOCARROT_CONSTS = {
    "يوكاروت_ستشيدولير_أنواع_TYPE_تشيكينج": "aiocarrot.scheduler.types.TYPE_CHECKING",
    "يوكاروت_ستشيدولير_ستشيدولير_TYPE_تشيكينج": "aiocarrot.scheduler.scheduler.TYPE_CHECKING",
    "يوكاروت_كاروت_TYPE_تشيكينج": "aiocarrot.carrot.TYPE_CHECKING",
    "يوكاروت_كونسومير_كونسومير_TYPE_تشيكينج": "aiocarrot.consumer.consumer.TYPE_CHECKING",
    "يوكاروت_كونسومير_وتيلس_TYPE_تشيكينج": "aiocarrot.consumer.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['aiocarrot', 'aiocarrot.carrot', 'aiocarrot.consumer.consumer', 'aiocarrot.consumer.types', 'aiocarrot.consumer.utils', 'aiocarrot.exceptions', 'aiocarrot.scheduler.scheduler', 'aiocarrot.scheduler.types']
IMPORT_CHECK = r"(?<![\w.])(?:aiocarrot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOCARROT_HELP = [
    "# aiocarrot - مكتبة aiocarrot للغة APL",
]

_AIOCARROT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiocarrot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOCARROT_CONSTS:
        return AIOCARROT_CONSTS[word]
    if word in AIOCARROT_FUNCS:
        return AIOCARROT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOCARROT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOCARROT_TOKEN.sub(_aiocarrot_replace, text)
