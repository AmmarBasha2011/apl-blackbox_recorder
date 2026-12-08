# مكتبة blackbox_recorder للغة APL

مكتبة blackbox_recorder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `blackbox_recorder`.

## التثبيت

```
عمار مكتبة تحميل blackbox_recorder
```

أو من داخل مشروعك:

```apl
استورد blackbox_recorder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `blackbox_recorder`، فلازم تكون متسطبة:

```
pip install blackbox-recorder
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 28، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلاكبوكس_ريكوردير_إعداد` | `blackbox_recorder.Config` | دالة |
| `بلاكبوكس_ريكوردير_إعداد_إلى_قاموس` | `blackbox_recorder.Config.to_dict` | دالة |
| `بلاكبوكس_ريكوردير_إعداد_ريسيت` | `blackbox_recorder.Config.reset` | دالة |
| `بلاكبوكس_ريكوردير_إيقاف` | `blackbox_recorder.stop` | دالة |
| `بلاكبوكس_ريكوردير_اسينك_تراسير` | `blackbox_recorder.AsyncTracer` | دالة |
| `بلاكبوكس_ريكوردير_اسينك_تراسير_تراك` | `blackbox_recorder.AsyncTracer.trace` | دالة |
| `بلاكبوكس_ريكوردير_بدء` | `blackbox_recorder.start` | دالة |
| `بلاكبوكس_ريكوردير_تراسير` | `blackbox_recorder.Tracer` | دالة |
| `بلاكبوكس_ريكوردير_تراسير_إيقاف` | `blackbox_recorder.Tracer.stop` | دالة |
| `بلاكبوكس_ريكوردير_تراسير_بدء` | `blackbox_recorder.Tracer.start` | دالة |
| `بلاكبوكس_ريكوردير_تراسير_جينيرات_تيميلين` | `blackbox_recorder.Tracer.generate_timeline` | دالة |
| `بلاكبوكس_ريكوردير_تراسير_جينيرات_ريبورت` | `blackbox_recorder.Tracer.generate_report` | دالة |
| `بلاكبوكس_ريكوردير_تراسير_هل_ينابليد` | `blackbox_recorder.Tracer.is_enabled` | دالة |
| `بلاكبوكس_ريكوردير_تراسير_يكسبورت_جسون` | `blackbox_recorder.Tracer.export_json` | دالة |
| `بلاكبوكس_ريكوردير_تيميلين` | `blackbox_recorder.timeline` | دالة |
| `بلاكبوكس_ريكوردير_تيميلين_يفينت` | `blackbox_recorder.TimelineEvent` | دالة |
| `بلاكبوكس_ريكوردير_تيميلين_يفينت_إلى_قاموس` | `blackbox_recorder.TimelineEvent.to_dict` | دالة |
| `بلاكبوكس_ريكوردير_جلب_اسينك_تراسير` | `blackbox_recorder.get_async_tracer` | دالة |
| `بلاكبوكس_ريكوردير_ريبورت` | `blackbox_recorder.report` | دالة |
| `بلاكبوكس_ريكوردير_ريكوردير` | `blackbox_recorder.Recorder` | دالة |
| `بلاكبوكس_ريكوردير_ساف_جسون` | `blackbox_recorder.save_json` | دالة |
| `بلاكبوكس_ريكوردير_ساف_ريبورت` | `blackbox_recorder.save_report` | دالة |
| `بلاكبوكس_ريكوردير_كونفيجور` | `blackbox_recorder.configure` | دالة |
| `بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات` | `blackbox_recorder.ExecutionData` | دالة |
| `بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات_إلى_قاموس` | `blackbox_recorder.ExecutionData.to_dict` | دالة |
| `بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات_ريكورد_استثناء` | `blackbox_recorder.ExecutionData.record_exception` | دالة |
| `بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات_ريكورد_استدعاء` | `blackbox_recorder.ExecutionData.record_call` | دالة |
| `بلاكبوكس_ريكوردير_يكسيكوتيون_بيانات_ريكورد_ريتورن` | `blackbox_recorder.ExecutionData.record_return` | دالة |
