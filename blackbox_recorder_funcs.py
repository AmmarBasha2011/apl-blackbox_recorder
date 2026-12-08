"""مولّد تلقائياً — مكتبة blackbox_recorder لـ APL.

مكتبة blackbox_recorder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blackbox_recorder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLACKBOX_RECORDER_FUNCS = {
    "بلاكبوكس_ريكوردير_إعداد": "blackbox_recorder.Config",
    "بلاكبوكس_ريكوردير_إعداد_إلى_قاموس": "blackbox_recorder.Config.to_dict",
    "بلاكبوكس_ريكوردير_إعداد_ريسيت": "blackbox_recorder.Config.reset",
    "بلاكبوكس_ريكوردير_إيقاف": "blackbox_recorder.stop",
    "بلاكبوكس_ريكوردير_اسينك_تراسير": "blackbox_recorder.AsyncTracer",
    "بلاكبوكس_ريكوردير_اسينك_تراسير_تراك": "blackbox_recorder.AsyncTracer.trace",
    "بلاكبوكس_ريكوردير_بدء": "blackbox_recorder.start",
    "بلاكبوكس_ريكوردير_تراسير": "blackbox_recorder.Tracer",
    "بلاكبوكس_ريكوردير_تراسير_إيقاف": "blackbox_recorder.Tracer.stop",
    "بلاكبوكس_ريكوردير_تراسير_بدء": "blackbox_recorder.Tracer.start",
    "بلاكبوكس_ريكوردير_تراسير_جينيرات_تيميلين": "blackbox_recorder.Tracer.generate_timeline",
    "بلاكبوكس_ريكوردير_تراسير_جينيرات_ريبورت": "blackbox_recorder.Tracer.generate_report",
    "بلاكبوكس_ريكوردير_تراسير_هل_ينابليد": "blackbox_recorder.Tracer.is_enabled",
    "بلاكبوكس_ريكوردير_تراسير_يكسبورت_جسون": "blackbox_recorder.Tracer.export_json",
    "بلاكبوكس_ريكوردير_تيميلين": "blackbox_recorder.timeline",
    "بلاكبوكس_ريكوردير_تيميلين_يفينت": "blackbox_recorder.TimelineEvent",
    "بلاكبوكس_ريكوردير_تيميلين_يفينت_إلى_قاموس": "blackbox_recorder.TimelineEvent.to_dict",
    "بلاكبوكس_ريكوردير_جلب_اسينك_تراسير": "blackbox_recorder.get_async_tracer",
    "بلاكبوكس_ريكوردير_ريبورت": "blackbox_recorder.report",
    "بلاكبوكس_ريكوردير_ريكوردير": "blackbox_recorder.Recorder",
    "بلاكبوكس_ريكوردير_ساف_جسون": "blackbox_recorder.save_json",
    "بلاكبوكس_ريكوردير_ساف_ريبورت": "blackbox_recorder.save_report",
    "بلاكبوكس_ريكوردير_كونفيجور": "blackbox_recorder.configure",
    "بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات": "blackbox_recorder.ExecutionData",
    "بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات_إلى_قاموس": "blackbox_recorder.ExecutionData.to_dict",
    "بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات_ريكورد_استثناء": "blackbox_recorder.ExecutionData.record_exception",
    "بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات_ريكورد_استدعاء": "blackbox_recorder.ExecutionData.record_call",
    "بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات_ريكورد_ريتورن": "blackbox_recorder.ExecutionData.record_return",
}

BLACKBOX_RECORDER_CONSTS = {
}

IMPORT_MODULES = ['blackbox_recorder']
IMPORT_CHECK = r"(?<![\w.])(?:blackbox_recorder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLACKBOX_RECORDER_HELP = [
    "# blackbox_recorder - مكتبة blackbox_recorder للغة APL",
]

_BLACKBOX_RECORDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _blackbox_recorder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLACKBOX_RECORDER_CONSTS:
        return BLACKBOX_RECORDER_CONSTS[word]
    if word in BLACKBOX_RECORDER_FUNCS:
        return BLACKBOX_RECORDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLACKBOX_RECORDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLACKBOX_RECORDER_TOKEN.sub(_blackbox_recorder_replace, text)
