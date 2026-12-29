Last updated: 2026-12-04

# مكتبة vosk للغة APL

مكتبة vosk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vosk`.

## التثبيت

```
عمار مكتبة تحميل vosk
```

أو من داخل مشروعك:

```apl
استورد vosk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vosk`، فلازم تكون متسطبة:

```
pip install vosk
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 46، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوسك_افتح_دل` | `vosk.open_dll` | دالة |
| `فوسك_باتش_ريكوجنيزير` | `vosk.BatchRecognizer` | دالة |
| `فوسك_باتش_ريكوجنيزير_اكسيبت_وافيفورم` | `vosk.BatchRecognizer.AcceptWaveform` | دالة |
| `فوسك_باتش_ريكوجنيزير_جلب_بيندينج_تشونكس` | `vosk.BatchRecognizer.GetPendingChunks` | دالة |
| `فوسك_باتش_ريكوجنيزير_فينيش_تدفق` | `vosk.BatchRecognizer.FinishStream` | دالة |
| `فوسك_باتش_ريكوجنيزير_نتيجة` | `vosk.BatchRecognizer.Result` | دالة |
| `فوسك_باتش_موديل` | `vosk.BatchModel` | دالة |
| `فوسك_باتش_موديل_انتظار` | `vosk.BatchModel.Wait` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير` | `vosk.transcriber.transcriber.Transcriber` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_بروسيس_تاسك_قائمة` | `vosk.transcriber.transcriber.Transcriber.process_task_list` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_بروسيس_تاسك_قائمة_بول` | `vosk.transcriber.transcriber.Transcriber.process_task_list_pool` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_بروسيس_تاسك_قائمة_سيرفير` | `vosk.transcriber.transcriber.Transcriber.process_task_list_server` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_بول_وركير` | `vosk.transcriber.transcriber.Transcriber.pool_worker` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_ريسامبل_فمبيج` | `vosk.transcriber.transcriber.Transcriber.resample_ffmpeg` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_ريسامبل_فمبيج_اسينك` | `vosk.transcriber.transcriber.Transcriber.resample_ffmpeg_async` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_ريكوجنيز_تدفق` | `vosk.transcriber.transcriber.Transcriber.recognize_stream` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_ريكوجنيز_تدفق_سيرفير` | `vosk.transcriber.transcriber.Transcriber.recognize_stream_server` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_سيرفير_وركير` | `vosk.transcriber.transcriber.Transcriber.server_worker` | دالة |
| `فوسك_ترانسكريبير_ترانسكريبير_ترانسكريبير_فورمات_نتيجة` | `vosk.transcriber.transcriber.Transcriber.format_result` | دالة |
| `فوسك_ترانسكريبير_كلي_مين` | `vosk.transcriber.cli.main` | دالة |
| `فوسك_جبو_ثريد_ينيت` | `vosk.GpuThreadInit` | دالة |
| `فوسك_جبو_ينيت` | `vosk.GpuInit` | دالة |
| `فوسك_سبك_موديل` | `vosk.SpkModel` | دالة |
| `فوسك_ضبط_سجل_ليفيل` | `vosk.SetLogLevel` | دالة |
| `فوسك_قائمة_لانجواجيس` | `vosk.list_languages` | دالة |
| `فوسك_قائمة_موديلس` | `vosk.list_models` | دالة |
| `فوسك_كالدي_ريكوجنيزير` | `vosk.KaldiRecognizer` | دالة |
| `فوسك_كالدي_ريكوجنيزير_اكسيبت_وافيفورم` | `vosk.KaldiRecognizer.AcceptWaveform` | دالة |
| `فوسك_كالدي_ريكوجنيزير_بارتيال_نتيجة` | `vosk.KaldiRecognizer.PartialResult` | دالة |
| `فوسك_كالدي_ريكوجنيزير_ريسيت` | `vosk.KaldiRecognizer.Reset` | دالة |
| `فوسك_كالدي_ريكوجنيزير_سرت_نتيجة` | `vosk.KaldiRecognizer.SrtResult` | دالة |
| `فوسك_كالدي_ريكوجنيزير_ضبط_NLSML` | `vosk.KaldiRecognizer.SetNLSML` | دالة |
| `فوسك_كالدي_ريكوجنيزير_ضبط_أقصى_التيرناتيفيس` | `vosk.KaldiRecognizer.SetMaxAlternatives` | دالة |
| `فوسك_كالدي_ريكوجنيزير_ضبط_بارتيال_كلمات` | `vosk.KaldiRecognizer.SetPartialWords` | دالة |
| `فوسك_كالدي_ريكوجنيزير_ضبط_جرامار` | `vosk.KaldiRecognizer.SetGrammar` | دالة |
| `فوسك_كالدي_ريكوجنيزير_ضبط_سبك_موديل` | `vosk.KaldiRecognizer.SetSpkModel` | دالة |
| `فوسك_كالدي_ريكوجنيزير_ضبط_كلمات` | `vosk.KaldiRecognizer.SetWords` | دالة |
| `فوسك_كالدي_ريكوجنيزير_فينال_نتيجة` | `vosk.KaldiRecognizer.FinalResult` | دالة |
| `فوسك_كالدي_ريكوجنيزير_نتيجة` | `vosk.KaldiRecognizer.Result` | دالة |
| `فوسك_موديل` | `vosk.Model` | دالة |
| `فوسك_موديل_جلب_موديل_حسب_اسم` | `vosk.Model.get_model_by_name` | دالة |
| `فوسك_موديل_جلب_موديل_حسب_لانج` | `vosk.Model.get_model_by_lang` | دالة |
| `فوسك_موديل_جلب_موديل_مسار` | `vosk.Model.get_model_path` | دالة |
| `فوسك_موديل_دونلود_بروجريس_هوك` | `vosk.Model.download_progress_hook` | دالة |
| `فوسك_موديل_دونلود_موديل` | `vosk.Model.download_model` | دالة |
| `فوسك_موديل_فوسك_موديل_جد_كلمة` | `vosk.Model.vosk_model_find_word` | دالة |
| `فوسك_MODEL_LIST_URL` | `vosk.MODEL_LIST_URL` | ثابت |
| `فوسك_MODEL_PRE_URL` | `vosk.MODEL_PRE_URL` | ثابت |
| `فوسك_ترانسكريبير_ترانسكريبير_CHUNK_SIZE` | `vosk.transcriber.transcriber.CHUNK_SIZE` | ثابت |
| `فوسك_ترانسكريبير_ترانسكريبير_عينة_RATE` | `vosk.transcriber.transcriber.SAMPLE_RATE` | ثابت |
