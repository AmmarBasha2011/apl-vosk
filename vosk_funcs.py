"""مولّد تلقائياً — مكتبة vosk لـ APL.

مكتبة vosk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vosk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VOSK_FUNCS = {
    "فوسك_افتح_دل": "vosk.open_dll",
    "فوسك_باتش_ريكوجنيزير": "vosk.BatchRecognizer",
    "فوسك_باتش_ريكوجنيزير_اكسيبت_وافيفورم": "vosk.BatchRecognizer.AcceptWaveform",
    "فوسك_باتش_ريكوجنيزير_جلب_بيندينج_تشونكس": "vosk.BatchRecognizer.GetPendingChunks",
    "فوسك_باتش_ريكوجنيزير_فينيش_تدفق": "vosk.BatchRecognizer.FinishStream",
    "فوسك_باتش_ريكوجنيزير_نتيجة": "vosk.BatchRecognizer.Result",
    "فوسك_باتش_موديل": "vosk.BatchModel",
    "فوسك_باتش_موديل_انتظار": "vosk.BatchModel.Wait",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير": "vosk.transcriber.transcriber.Transcriber",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_بروسيس_تاسك_قائمة": "vosk.transcriber.transcriber.Transcriber.process_task_list",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_بروسيس_تاسك_قائمة_بول": "vosk.transcriber.transcriber.Transcriber.process_task_list_pool",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_بروسيس_تاسك_قائمة_سيرفير": "vosk.transcriber.transcriber.Transcriber.process_task_list_server",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_بول_وركير": "vosk.transcriber.transcriber.Transcriber.pool_worker",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_ريسامبل_فمبيج": "vosk.transcriber.transcriber.Transcriber.resample_ffmpeg",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_ريسامبل_فمبيج_اسينك": "vosk.transcriber.transcriber.Transcriber.resample_ffmpeg_async",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_ريكوجنيز_تدفق": "vosk.transcriber.transcriber.Transcriber.recognize_stream",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_ريكوجنيز_تدفق_سيرفير": "vosk.transcriber.transcriber.Transcriber.recognize_stream_server",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_سيرفير_وركير": "vosk.transcriber.transcriber.Transcriber.server_worker",
    "فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_فورمات_نتيجة": "vosk.transcriber.transcriber.Transcriber.format_result",
    "فوسك_ترانسكريبير_كلي_مين": "vosk.transcriber.cli.main",
    "فوسك_جبو_ثريد_ينيت": "vosk.GpuThreadInit",
    "فوسك_جبو_ينيت": "vosk.GpuInit",
    "فوسك_سبك_موديل": "vosk.SpkModel",
    "فوسك_ضبط_سجل_ليفيل": "vosk.SetLogLevel",
    "فوسك_قائمة_لانجواجيس": "vosk.list_languages",
    "فوسك_قائمة_موديلس": "vosk.list_models",
    "فوسك_كالدي_ريكوجنيزير": "vosk.KaldiRecognizer",
    "فوسك_كالدي_ريكوجنيزير_اكسيبت_وافيفورم": "vosk.KaldiRecognizer.AcceptWaveform",
    "فوسك_كالدي_ريكوجنيزير_بارتيال_نتيجة": "vosk.KaldiRecognizer.PartialResult",
    "فوسك_كالدي_ريكوجنيزير_ريسيت": "vosk.KaldiRecognizer.Reset",
    "فوسك_كالدي_ريكوجنيزير_سرت_نتيجة": "vosk.KaldiRecognizer.SrtResult",
    "فوسك_كالدي_ريكوجنيزير_ضبط_NLSML": "vosk.KaldiRecognizer.SetNLSML",
    "فوسك_كالدي_ريكوجنيزير_ضبط_أقصى_التيرناتيفيس": "vosk.KaldiRecognizer.SetMaxAlternatives",
    "فوسك_كالدي_ريكوجنيزير_ضبط_بارتيال_كلمات": "vosk.KaldiRecognizer.SetPartialWords",
    "فوسك_كالدي_ريكوجنيزير_ضبط_جرامار": "vosk.KaldiRecognizer.SetGrammar",
    "فوسك_كالدي_ريكوجنيزير_ضبط_سبك_موديل": "vosk.KaldiRecognizer.SetSpkModel",
    "فوسك_كالدي_ريكوجنيزير_ضبط_كلمات": "vosk.KaldiRecognizer.SetWords",
    "فوسك_كالدي_ريكوجنيزير_فينال_نتيجة": "vosk.KaldiRecognizer.FinalResult",
    "فوسك_كالدي_ريكوجنيزير_نتيجة": "vosk.KaldiRecognizer.Result",
    "فوسك_موديل": "vosk.Model",
    "فوسك_موديل_جلب_موديل_حسب_اسم": "vosk.Model.get_model_by_name",
    "فوسك_موديل_جلب_موديل_حسب_لانج": "vosk.Model.get_model_by_lang",
    "فوسك_موديل_جلب_موديل_مسار": "vosk.Model.get_model_path",
    "فوسك_موديل_دونلود_بروجريس_هوك": "vosk.Model.download_progress_hook",
    "فوسك_موديل_دونلود_موديل": "vosk.Model.download_model",
    "فوسك_موديل_فوسك_موديل_جد_كلمة": "vosk.Model.vosk_model_find_word",
}

VOSK_CONSTS = {
    "فوسك_MODEL_LIST_URL": "vosk.MODEL_LIST_URL",
    "فوسك_MODEL_PRE_URL": "vosk.MODEL_PRE_URL",
    "فوسك_ترانسكريبير_ترانسكريبير_CHUNK_SIZE": "vosk.transcriber.transcriber.CHUNK_SIZE",
    "فوسك_ترانسكريبير_ترانسكريبير_عينة_RATE": "vosk.transcriber.transcriber.SAMPLE_RATE",
}

IMPORT_MODULES = ['vosk', 'vosk.transcriber.cli', 'vosk.transcriber.transcriber']
IMPORT_CHECK = r"(?<![\w.])(?:vosk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VOSK_HELP = [
    "# vosk - مكتبة vosk للغة APL",
]

_VOSK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vosk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VOSK_CONSTS:
        return VOSK_CONSTS[word]
    if word in VOSK_FUNCS:
        return VOSK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VOSK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VOSK_TOKEN.sub(_vosk_replace, text)
