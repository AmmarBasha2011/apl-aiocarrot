# مكتبة aiocarrot للغة APL

مكتبة aiocarrot للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiocarrot`.

## التثبيت

```
عمار مكتبة تحميل aiocarrot
```

أو من داخل مشروعك:

```apl
استورد aiocarrot
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiocarrot`، فلازم تكون متسطبة:

```
pip install aiocarrot
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 32، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوكاروت_ستشيدولير_أنواع_تاسك` | `aiocarrot.scheduler.types.Task` | دالة |
| `يوكاروت_ستشيدولير_أنواع_تاسك_شغّل` | `aiocarrot.scheduler.types.Task.run` | دالة |
| `يوكاروت_ستشيدولير_أنواع_تاسك_هل_دوي` | `aiocarrot.scheduler.types.Task.is_due` | دالة |
| `يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير` | `aiocarrot.scheduler.scheduler.Scheduler` | دالة |
| `يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_أضف_تاسك` | `aiocarrot.scheduler.scheduler.Scheduler.add_task` | دالة |
| `يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_إيقاف` | `aiocarrot.scheduler.scheduler.Scheduler.stop` | دالة |
| `يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_امسح` | `aiocarrot.scheduler.scheduler.Scheduler.clear` | دالة |
| `يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_بدء` | `aiocarrot.scheduler.scheduler.Scheduler.start` | دالة |
| `يوكاروت_ستشيدولير_ستشيدولير_ستشيدولير_ريلود` | `aiocarrot.scheduler.scheduler.Scheduler.reload` | دالة |
| `يوكاروت_كاروت_كاروت` | `aiocarrot.carrot.Carrot` | دالة |
| `يوكاروت_كاروت_كاروت_سيتوب_كونسومير` | `aiocarrot.carrot.Carrot.setup_consumer` | دالة |
| `يوكاروت_كاروت_كاروت_سيند` | `aiocarrot.carrot.Carrot.send` | دالة |
| `يوكاروت_كاروت_كاروت_شغّل` | `aiocarrot.carrot.Carrot.run` | دالة |
| `يوكاروت_كاروت_كاروت_شوتدون` | `aiocarrot.carrot.Carrot.shutdown` | دالة |
| `يوكاروت_كونسومير_أنواع_ديبيندانت` | `aiocarrot.consumer.types.Dependant` | دالة |
| `يوكاروت_كونسومير_أنواع_فيلد` | `aiocarrot.consumer.types.Field` | دالة |
| `يوكاروت_كونسومير_أنواع_فيلد_فاليدات` | `aiocarrot.consumer.types.Field.validate` | دالة |
| `يوكاروت_كونسومير_أنواع_ميساج` | `aiocarrot.consumer.types.Message` | دالة |
| `يوكاروت_كونسومير_كونسومير_كونسومير` | `aiocarrot.consumer.consumer.Consumer` | دالة |
| `يوكاروت_كونسومير_كونسومير_كونسومير_إنشاء_ميساج` | `aiocarrot.consumer.consumer.Consumer.create_message` | دالة |
| `يوكاروت_كونسومير_كونسومير_كونسومير_تضمين_كونسومير` | `aiocarrot.consumer.consumer.Consumer.include_consumer` | دالة |
| `يوكاروت_كونسومير_كونسومير_كونسومير_عند_ميساج` | `aiocarrot.consumer.consumer.Consumer.on_message` | دالة |
| `يوكاروت_كونسومير_كونسومير_كونسومير_ميساج` | `aiocarrot.consumer.consumer.Consumer.message` | دالة |
| `يوكاروت_كونسومير_كونسومير_مجرد_كونسومير` | `aiocarrot.consumer.consumer.AbstractConsumer` | دالة |
| `يوكاروت_كونسومير_كونسومير_مجرد_كونسومير_إنشاء_ميساج` | `aiocarrot.consumer.consumer.AbstractConsumer.create_message` | دالة |
| `يوكاروت_كونسومير_كونسومير_مجرد_كونسومير_عند_ميساج` | `aiocarrot.consumer.consumer.AbstractConsumer.on_message` | دالة |
| `يوكاروت_كونسومير_كونسومير_مجرد_كونسومير_ميساج` | `aiocarrot.consumer.consumer.AbstractConsumer.message` | دالة |
| `يوكاروت_كونسومير_وتيلس_جلب_بارام_فيلد` | `aiocarrot.consumer.utils.get_param_field` | دالة |
| `يوكاروت_كونسومير_وتيلس_جلب_ديبيندانت` | `aiocarrot.consumer.utils.get_dependant` | دالة |
| `يوكاروت_كونسومير_وتيلس_لاشيء_بارام_رتّب` | `aiocarrot.consumer.utils.none_param_sort` | دالة |
| `يوكاروت_يكسيبتيونس_كاروت_خطأ` | `aiocarrot.exceptions.CarrotError` | دالة |
| `يوكاروت_يكسيبتيونس_ميساج_يكسيستس_خطأ` | `aiocarrot.exceptions.MessageExistsError` | دالة |
| `يوكاروت_ستشيدولير_أنواع_TYPE_تشيكينج` | `aiocarrot.scheduler.types.TYPE_CHECKING` | ثابت |
| `يوكاروت_ستشيدولير_ستشيدولير_TYPE_تشيكينج` | `aiocarrot.scheduler.scheduler.TYPE_CHECKING` | ثابت |
| `يوكاروت_كاروت_TYPE_تشيكينج` | `aiocarrot.carrot.TYPE_CHECKING` | ثابت |
| `يوكاروت_كونسومير_كونسومير_TYPE_تشيكينج` | `aiocarrot.consumer.consumer.TYPE_CHECKING` | ثابت |
| `يوكاروت_كونسومير_وتيلس_TYPE_تشيكينج` | `aiocarrot.consumer.utils.TYPE_CHECKING` | ثابت |
