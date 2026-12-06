# مكتبة fastf1 للغة APL

مكتبة fastf1 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastf1`.

## التثبيت

```
عمار مكتبة تحميل fastf1
```

أو من داخل مشروعك:

```apl
استورد fastf1
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastf1`، فلازم تكون متسطبة:

```
pip install fastf1
```

## الكلمات اللي بتضيفها

**211 عنصراً عربياً** (الدوال: 183، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستف_1_ريق_ذاكرة_مؤقتة` | `fastf1.req.Cache` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_ابي_ريكويست_غلاف` | `fastf1.req.Cache.api_request_wrapper` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_احذف_ريسبونس` | `fastf1.req.Cache.delete_response` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة` | `fastf1.req.Cache.clear_cache` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_معلومات` | `fastf1.req.Cache.get_cache_info` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_ديسابليد` | `fastf1.req.Cache.disabled` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_ريكويستس_بوست` | `fastf1.req.Cache.requests_post` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_ريكويستس_جلب` | `fastf1.req.Cache.requests_get` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_سي_نمط` | `fastf1.req.Cache.ci_mode` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_ضبط_ديسابليد` | `fastf1.req.Cache.set_disabled` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_ضبط_ينابليد` | `fastf1.req.Cache.set_enabled` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_كونفيجور` | `fastf1.req.Cache.configure` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_وفلين_نمط` | `fastf1.req.Cache.offline_mode` | دالة |
| `فاستف_1_ريق_ذاكرة_مؤقتة_ينابل_ذاكرة_مؤقتة` | `fastf1.req.Cache.enable_cache` | دالة |
| `فاستف_1_كور_تيليميتري` | `fastf1.core.Telemetry` | دالة |
| `فاستف_1_كور_تيليميتري_أضف_تراك_ستاتوس` | `fastf1.core.Telemetry.add_track_status` | دالة |
| `فاستف_1_كور_تيليميتري_أضف_دريفير_اهيد` | `fastf1.core.Telemetry.add_driver_ahead` | دالة |
| `فاستف_1_كور_تيليميتري_أضف_ديستانك` | `fastf1.core.Telemetry.add_distance` | دالة |
| `فاستف_1_كور_تيليميتري_أضف_ديفيرينتيال_ديستانك` | `fastf1.core.Telemetry.add_differential_distance` | دالة |
| `فاستف_1_كور_تيليميتري_أضف_ريلاتيف_ديستانك` | `fastf1.core.Telemetry.add_relative_distance` | دالة |
| `فاستف_1_كور_تيليميتري_اربط` | `fastf1.core.Telemetry.join` | دالة |
| `فاستف_1_كور_تيليميتري_جلب_أول_نون_زيرو_وقت_فهرس` | `fastf1.core.Telemetry.get_first_non_zero_time_index` | دالة |
| `فاستف_1_كور_تيليميتري_ريجيستير_جديد_تشانيل` | `fastf1.core.Telemetry.register_new_channel` | دالة |
| `فاستف_1_كور_تيليميتري_ريسامبل_تشانيلس` | `fastf1.core.Telemetry.resample_channels` | دالة |
| `فاستف_1_كور_تيليميتري_شريحة_حسب_لاب` | `fastf1.core.Telemetry.slice_by_lap` | دالة |
| `فاستف_1_كور_تيليميتري_شريحة_حسب_ماسك` | `fastf1.core.Telemetry.slice_by_mask` | دالة |
| `فاستف_1_كور_تيليميتري_شريحة_حسب_وقت` | `fastf1.core.Telemetry.slice_by_time` | دالة |
| `فاستف_1_كور_تيليميتري_فيل_ميسينج` | `fastf1.core.Telemetry.fill_missing` | دالة |
| `فاستف_1_كور_تيليميتري_كالكولات_دريفير_اهيد` | `fastf1.core.Telemetry.calculate_driver_ahead` | دالة |
| `فاستف_1_كور_تيليميتري_كالكولات_ديفيرينتيال_ديستانك` | `fastf1.core.Telemetry.calculate_differential_distance` | دالة |
| `فاستف_1_كور_تيليميتري_ميرج` | `fastf1.core.Telemetry.merge` | دالة |
| `فاستف_1_كور_تيليميتري_ميرج_تشانيلس` | `fastf1.core.Telemetry.merge_channels` | دالة |
| `فاستف_1_كور_تيليميتري_ينتيجرات_ديستانك` | `fastf1.core.Telemetry.integrate_distance` | دالة |
| `فاستف_1_كور_دريفير_نتيجة` | `fastf1.core.DriverResult` | دالة |
| `فاستف_1_كور_سيسيون` | `fastf1.core.Session` | دالة |
| `فاستف_1_كور_سيسيون_جلب_دريفير` | `fastf1.core.Session.get_driver` | دالة |
| `فاستف_1_كور_سيسيون_جلب_سيركويت_معلومات` | `fastf1.core.Session.get_circuit_info` | دالة |
| `فاستف_1_كور_سيسيون_حمّل` | `fastf1.core.Session.load` | دالة |
| `فاستف_1_كور_سيسيون_ريسولتس` | `fastf1.core.SessionResults` | دالة |
| `فاستف_1_كور_لاب` | `fastf1.core.Lap` | دالة |
| `فاستف_1_كور_لاب_تيليميتري` | `fastf1.core.Lap.telemetry` | دالة |
| `فاستف_1_كور_لاب_جلب_بوس_بيانات` | `fastf1.core.Lap.get_pos_data` | دالة |
| `فاستف_1_كور_لاب_جلب_تيليميتري` | `fastf1.core.Lap.get_telemetry` | دالة |
| `فاستف_1_كور_لاب_جلب_كار_بيانات` | `fastf1.core.Lap.get_car_data` | دالة |
| `فاستف_1_كور_لاب_جلب_ويثير_بيانات` | `fastf1.core.Lap.get_weather_data` | دالة |
| `فاستف_1_كور_لابس` | `fastf1.core.Laps` | دالة |
| `فاستف_1_كور_لابس_اربط` | `fastf1.core.Laps.join` | دالة |
| `فاستف_1_كور_لابس_بيك_اكورات` | `fastf1.core.Laps.pick_accurate` | دالة |
| `فاستف_1_كور_لابس_بيك_بوكس_لابس` | `fastf1.core.Laps.pick_box_laps` | دالة |
| `فاستف_1_كور_لابس_بيك_تراك_ستاتوس` | `fastf1.core.Laps.pick_track_status` | دالة |
| `فاستف_1_كور_لابس_بيك_تير` | `fastf1.core.Laps.pick_tyre` | دالة |
| `فاستف_1_كور_لابس_بيك_تيم` | `fastf1.core.Laps.pick_team` | دالة |
| `فاستف_1_كور_لابس_بيك_تيمس` | `fastf1.core.Laps.pick_teams` | دالة |
| `فاستف_1_كور_لابس_بيك_دريفير` | `fastf1.core.Laps.pick_driver` | دالة |
| `فاستف_1_كور_لابس_بيك_دريفيرس` | `fastf1.core.Laps.pick_drivers` | دالة |
| `فاستف_1_كور_لابس_بيك_فاستيست` | `fastf1.core.Laps.pick_fastest` | دالة |
| `فاستف_1_كور_لابس_بيك_كومباوندس` | `fastf1.core.Laps.pick_compounds` | دالة |
| `فاستف_1_كور_لابس_بيك_كويكلابس` | `fastf1.core.Laps.pick_quicklaps` | دالة |
| `فاستف_1_كور_لابس_بيك_لاب` | `fastf1.core.Laps.pick_lap` | دالة |
| `فاستف_1_كور_لابس_بيك_لابس` | `fastf1.core.Laps.pick_laps` | دالة |
| `فاستف_1_كور_لابس_بيك_نوت_ديليتيد` | `fastf1.core.Laps.pick_not_deleted` | دالة |
| `فاستف_1_كور_لابس_بيك_و_بوكس` | `fastf1.core.Laps.pick_wo_box` | دالة |
| `فاستف_1_كور_لابس_تيليميتري` | `fastf1.core.Laps.telemetry` | دالة |
| `فاستف_1_كور_لابس_جلب_بوس_بيانات` | `fastf1.core.Laps.get_pos_data` | دالة |
| `فاستف_1_كور_لابس_جلب_تيليميتري` | `fastf1.core.Laps.get_telemetry` | دالة |
| `فاستف_1_كور_لابس_جلب_كار_بيانات` | `fastf1.core.Laps.get_car_data` | دالة |
| `فاستف_1_كور_لابس_جلب_ويثير_بيانات` | `fastf1.core.Laps.get_weather_data` | دالة |
| `فاستف_1_كور_لابس_قسّم_كواليفينج_سيسيونس` | `fastf1.core.Laps.split_qualifying_sessions` | دالة |
| `فاستف_1_كور_لابس_ميرج` | `fastf1.core.Laps.merge` | دالة |
| `فاستف_1_كور_لابس_يتيرلابس` | `fastf1.core.Laps.iterlaps` | دالة |
| `فاستف_1_لوجير_تسجيل_ماناجير` | `fastf1.logger.LoggingManager` | دالة |
| `فاستف_1_لوجير_تسجيل_ماناجير_جلب_تشيلد` | `fastf1.logger.LoggingManager.get_child` | دالة |
| `فاستف_1_لوجير_تسجيل_ماناجير_ضبط_ليفيل` | `fastf1.logger.LoggingManager.set_level` | دالة |
| `فاستف_1_لوجير_جلب_لوجير` | `fastf1.logger.get_logger` | دالة |
| `فاستف_1_لوجير_سوفت_يكسيبتيونس` | `fastf1.logger.soft_exceptions` | دالة |
| `فاستف_1_لوجير_ضبط_سجل_ليفيل` | `fastf1.logger.set_log_level` | دالة |
| `فاستف_1_ليجاسي_ينجيكت_دريفير_اهيد` | `fastf1.legacy.inject_driver_ahead` | دالة |
| `فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات` | `fastf1.livetiming.data.LiveTimingData` | دالة |
| `فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات_جلب` | `fastf1.livetiming.data.LiveTimingData.get` | دالة |
| `فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات_حمّل` | `fastf1.livetiming.data.LiveTimingData.load` | دالة |
| `فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات_قائمة_كاتيجوريس` | `fastf1.livetiming.data.LiveTimingData.list_categories` | دالة |
| `فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات_يملك` | `fastf1.livetiming.data.LiveTimingData.has` | دالة |
| `فاستف_1_ليفيتيمينج_كلينت_سيجنال_R_كلينت` | `fastf1.livetiming.client.SignalRClient` | دالة |
| `فاستف_1_ليفيتيمينج_كلينت_سيجنال_R_كلينت_اسينك_بدء` | `fastf1.livetiming.client.SignalRClient.async_start` | دالة |
| `فاستف_1_ليفيتيمينج_كلينت_سيجنال_R_كلينت_بدء` | `fastf1.livetiming.client.SignalRClient.start` | دالة |
| `فاستف_1_ليفيتيمينج_كلينت_ميساجيس_فروم_راو` | `fastf1.livetiming.client.messages_from_raw` | دالة |
| `فاستف_1_مفابي_ابي_جلب_سيركويت` | `fastf1.mvapi.api.get_circuit` | دالة |
| `فاستف_1_مفابي_بيانات_جلب_سيركويت_معلومات` | `fastf1.mvapi.data.get_circuit_info` | دالة |
| `فاستف_1_مفابي_بيانات_سيركويت_معلومات` | `fastf1.mvapi.data.CircuitInfo` | دالة |
| `فاستف_1_مفابي_بيانات_سيركويت_معلومات_أضف_ماركير_ديستانك` | `fastf1.mvapi.data.CircuitInfo.add_marker_distance` | دالة |
| `فاستف_1_وتيلس_إلى_تاريخ_ووقت` | `fastf1.utils.to_datetime` | دالة |
| `فاستف_1_وتيلس_إلى_فرق_زمني` | `fastf1.utils.to_timedelta` | دالة |
| `فاستف_1_وتيلس_ريكورسيف_قاموس_جلب` | `fastf1.utils.recursive_dict_get` | دالة |
| `فاستف_1_يرجاست_ستروكتور_تاريخ_فروم_يرجاست` | `fastf1.ergast.structure.date_from_ergast` | دالة |
| `فاستف_1_يرجاست_ستروكتور_ساف_صحيح` | `fastf1.ergast.structure.save_int` | دالة |
| `فاستف_1_يرجاست_ستروكتور_ساف_عشري` | `fastf1.ergast.structure.save_float` | دالة |
| `فاستف_1_يرجاست_ستروكتور_فرق_زمني_فروم_يرجاست` | `fastf1.ergast.structure.timedelta_from_ergast` | دالة |
| `فاستف_1_يرجاست_ستروكتور_وقت_فروم_يرجاست` | `fastf1.ergast.structure.time_from_ergast` | دالة |
| `فاستف_1_يرجاست_سفينكس_ابي_مابينج_ديريكتيف` | `fastf1.ergast.sphinx.ApiMappingDirective` | دالة |
| `فاستف_1_يرجاست_سفينكس_ابي_مابينج_ديريكتيف_شغّل` | `fastf1.ergast.sphinx.ApiMappingDirective.run` | دالة |
| `فاستف_1_يرجاست_سفينكس_سيتوب` | `fastf1.ergast.sphinx.setup` | دالة |
| `فاستف_1_يرجاست_ليجاسي_فيتش_ريسولتس` | `fastf1.ergast.legacy.fetch_results` | دالة |
| `فاستف_1_يرجاست_ليجاسي_فيتش_سيسون` | `fastf1.ergast.legacy.fetch_season` | دالة |
| `فاستف_1_يرجاست_ليجاسي_فيتش_يوم` | `fastf1.ergast.legacy.fetch_day` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست` | `fastf1.ergast.interface.Ergast` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_بيت_ستوبس` | `fastf1.ergast.interface.Ergast.get_pit_stops` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_دريفير_ستاندينجس` | `fastf1.ergast.interface.Ergast.get_driver_standings` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_دريفير_معلومات` | `fastf1.ergast.interface.Ergast.get_driver_info` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_راك_ريسولتس` | `fastf1.ergast.interface.Ergast.get_race_results` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_راك_ستشيدول` | `fastf1.ergast.interface.Ergast.get_race_schedule` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_سبرينت_ريسولتس` | `fastf1.ergast.interface.Ergast.get_sprint_results` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_سيركويتس` | `fastf1.ergast.interface.Ergast.get_circuits` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_سيسونس` | `fastf1.ergast.interface.Ergast.get_seasons` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_فينيشينج_ستاتوس` | `fastf1.ergast.interface.Ergast.get_finishing_status` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_كواليفينج_ريسولتس` | `fastf1.ergast.interface.Ergast.get_qualifying_results` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_كونستروكتور_ستاندينجس` | `fastf1.ergast.interface.Ergast.get_constructor_standings` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_كونستروكتور_معلومات` | `fastf1.ergast.interface.Ergast.get_constructor_info` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_لاب_تيميس` | `fastf1.ergast.interface.Ergast.get_lap_times` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_راو_ريسبونس` | `fastf1.ergast.interface.ErgastRawResponse` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_ريسبونس_ميكسين` | `fastf1.ergast.interface.ErgastResponseMixin` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_ريسبونس_ميكسين_جلب_التالي_نتيجة_باج` | `fastf1.ergast.interface.ErgastResponseMixin.get_next_result_page` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_ريسبونس_ميكسين_جلب_بريف_نتيجة_باج` | `fastf1.ergast.interface.ErgastResponseMixin.get_prev_result_page` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_سيمبل_ريسبونس` | `fastf1.ergast.interface.ErgastSimpleResponse` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_مولتي_ريسبونس` | `fastf1.ergast.interface.ErgastMultiResponse` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_نتيجة_سيريس` | `fastf1.ergast.interface.ErgastResultSeries` | دالة |
| `فاستف_1_يرجاست_ينتيرفاك_يرجاست_نتيجة_فرام` | `fastf1.ergast.interface.ErgastResultFrame` | دالة |
| `فاستف_1_يفينتس_جلب_تيستينج_سيسيون` | `fastf1.events.get_testing_session` | دالة |
| `فاستف_1_يفينتس_جلب_تيستينج_يفينت` | `fastf1.events.get_testing_event` | دالة |
| `فاستف_1_يفينتس_جلب_سيسيون` | `fastf1.events.get_session` | دالة |
| `فاستف_1_يفينتس_جلب_يفينت` | `fastf1.events.get_event` | دالة |
| `فاستف_1_يفينتس_جلب_يفينت_ستشيدول` | `fastf1.events.get_event_schedule` | دالة |
| `فاستف_1_يفينتس_جلب_يفينتس_ريمينينج` | `fastf1.events.get_events_remaining` | دالة |
| `فاستف_1_يفينتس_يفينت` | `fastf1.events.Event` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_براكتيك` | `fastf1.events.Event.get_practice` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_راك` | `fastf1.events.Event.get_race` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_سبرينت` | `fastf1.events.Event.get_sprint` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_سبرينت_شوتاوت` | `fastf1.events.Event.get_sprint_shootout` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_سبرينت_كواليفينج` | `fastf1.events.Event.get_sprint_qualifying` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_سيسيون` | `fastf1.events.Event.get_session` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_سيسيون_اسم` | `fastf1.events.Event.get_session_name` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_سيسيون_تاريخ` | `fastf1.events.Event.get_session_date` | دالة |
| `فاستف_1_يفينتس_يفينت_جلب_كواليفينج` | `fastf1.events.Event.get_qualifying` | دالة |
| `فاستف_1_يفينتس_يفينت_ستشيدول` | `fastf1.events.EventSchedule` | دالة |
| `فاستف_1_يفينتس_يفينت_ستشيدول_جلب_يفينت_حسب_اسم` | `fastf1.events.EventSchedule.get_event_by_name` | دالة |
| `فاستف_1_يفينتس_يفينت_ستشيدول_جلب_يفينت_حسب_راوند` | `fastf1.events.EventSchedule.get_event_by_round` | دالة |
| `فاستف_1_يفينتس_يفينت_ستشيدول_هل_تيستينج` | `fastf1.events.EventSchedule.is_testing` | دالة |
| `فاستف_1_يفينتس_يفينت_هل_تيستينج` | `fastf1.events.Event.is_testing` | دالة |
| `فاستف_1_يكسيبتيونس_F_1_اوث_خطأ` | `fastf1.exceptions.F1AuthError` | دالة |
| `فاستف_1_يكسيبتيونس_بيانات_نوت_لوديد_خطأ` | `fastf1.exceptions.DataNotLoadedError` | دالة |
| `فاستف_1_يكسيبتيونس_فاست_F_1_كريتيكال_خطأ` | `fastf1.exceptions.FastF1CriticalError` | دالة |
| `فاستف_1_يكسيبتيونس_فوزي_طابق_خطأ` | `fastf1.exceptions.FuzzyMatchError` | دالة |
| `فاستف_1_يكسيبتيونس_معدل_حد_يكسيديد_خطأ` | `fastf1.exceptions.RateLimitExceededError` | دالة |
| `فاستف_1_يكسيبتيونس_نو_لاب_بيانات_خطأ` | `fastf1.exceptions.NoLapDataError` | دالة |
| `فاستف_1_يكسيبتيونس_يرجاست_جسون_خطأ` | `fastf1.exceptions.ErgastJsonError` | دالة |
| `فاستف_1_يكسيبتيونس_يرجاست_خطأ` | `fastf1.exceptions.ErgastError` | دالة |
| `فاستف_1_يكسيبتيونس_يرجاست_ينفاليد_ريكويست_خطأ` | `fastf1.exceptions.ErgastInvalidRequestError` | دالة |
| `فاستف_1_ينتيرنالس_بارسينج_هيلبيرس_إلى_تاريخ_ووقت` | `fastf1.internals.parsing_helpers.to_datetime` | دالة |
| `فاستف_1_ينتيرنالس_بارسينج_هيلبيرس_إلى_فرق_زمني` | `fastf1.internals.parsing_helpers.to_timedelta` | دالة |
| `فاستف_1_ينتيرنالس_بارسينج_هيلبيرس_ريكورسيف_قاموس_جلب` | `fastf1.internals.parsing_helpers.recursive_dict_get` | دالة |
| `فاستف_1_ينتيرنالس_بانداس_أساس_أساس_بيانات_فرام` | `fastf1.internals.pandas_base.BaseDataFrame` | دالة |
| `فاستف_1_ينتيرنالس_بانداس_أساس_أساس_سيريس` | `fastf1.internals.pandas_base.BaseSeries` | دالة |
| `فاستف_1_ينتيرنالس_بانداس_يكستينسيونس_إنشاء_دف_فاست` | `fastf1.internals.pandas_extensions.create_df_fast` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_امسح_توكين` | `fastf1.internals.f1account.clear_token` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_بروسير_لوجين_بروسير` | `fastf1.internals.f1account.browser.login_browser` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ترانسبورت_ليفيتيمينج_اوث_ادابتير` | `fastf1.internals.f1account.transport.LivetimingAuthAdapter` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ترانسبورت_ليفيتيمينج_اوث_ادابتير_سيند` | `fastf1.internals.f1account.transport.LivetimingAuthAdapter.send` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير` | `fastf1.internals.f1account.tokens.TokenManager` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_امسح` | `fastf1.internals.f1account.tokens.TokenManager.clear` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_جلب` | `fastf1.internals.f1account.tokens.TokenManager.get` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_جلب_ستوريد` | `fastf1.internals.f1account.tokens.TokenManager.get_stored` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_ستور` | `fastf1.internals.f1account.tokens.TokenManager.store` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_سوبسكريبتيون_توكين` | `fastf1.internals.f1account.tokens.SubscriptionToken` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_سوبسكريبتيون_توكين_فروم_جوت` | `fastf1.internals.f1account.tokens.SubscriptionToken.from_jwt` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_سوبسكريبتيون_توكين_هل_فاليد` | `fastf1.internals.f1account.tokens.SubscriptionToken.is_valid` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_جلب_اوث_ميثود` | `fastf1.internals.f1account.get_auth_method` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_جلب_توكين` | `fastf1.internals.f1account.get_token` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_اوث_إعداد` | `fastf1.internals.f1account.discovery.AuthConfig` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_بارس_فرونتيند_إعداد` | `fastf1.internals.f1account.discovery.parse_frontend_config` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_فيتش_إعداد` | `fastf1.internals.f1account.discovery.fetch_config` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ضبط_اوث_ميثود` | `fastf1.internals.f1account.set_auth_method` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_افتراضي_لوجين` | `fastf1.internals.f1account.login.default_login` | دالة |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_لوجين` | `fastf1.internals.f1account.login.login` | دالة |
| `فاستف_1_ينتيرنالس_فوزي_فوزي_ماتشير` | `fastf1.internals.fuzzy.fuzzy_matcher` | دالة |
| `فاستف_1_ريق_ليفيتيمينج_URL` | `fastf1.req.LIVETIMING_URL` | ثابت |
| `فاستف_1_كور_تيليميتري_تيليميتري_فريكوينسي` | `fastf1.core.Telemetry.TELEMETRY_FREQUENCY` | ثابت |
| `فاستف_1_كور_لابس_كويكلاب_ثريشولد` | `fastf1.core.Laps.QUICKLAP_THRESHOLD` | ثابت |
| `فاستف_1_ليجاسي_ريفيرينك_LAP_ريسولوتيون` | `fastf1.legacy.REFERENCE_LAP_RESOLUTION` | ثابت |
| `فاستف_1_مفابي_ابي_HOST` | `fastf1.mvapi.api.HOST` | ثابت |
| `فاستف_1_مفابي_ابي_PROTO` | `fastf1.mvapi.api.PROTO` | ثابت |
| `فاستف_1_يرجاست_ينتيرفاك_BASE_URL` | `fastf1.ergast.interface.BASE_URL` | ثابت |
| `فاستف_1_يرجاست_ينتيرفاك_مهلة` | `fastf1.ergast.interface.TIMEOUT` | ثابت |
| `فاستف_1_ينتيرنالس_بانداس_يكستينسيونس_إنشاء_DF_FAST` | `fastf1.internals.pandas_extensions.CREATE_DF_FAST` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ENV_AUTH_ميثود` | `fastf1.internals.f1account.ENV_AUTH_METHOD` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_بروسير_JWKS_URL` | `fastf1.internals.f1account.browser.JWKS_URL` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_بروسير_LOGIN_URL` | `fastf1.internals.f1account.browser.LOGIN_URL` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ترانسبورت_ليفيتيمينج_URL` | `fastf1.internals.f1account.transport.LIVETIMING_URL` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_فيرسيون` | `fastf1.internals.f1account.tokens.TokenManager.VERSION` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_يكسبيري_مارجين` | `fastf1.internals.f1account.tokens.EXPIRY_MARGIN` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_إعداد_سكريبت_URL` | `fastf1.internals.f1account.discovery.CONFIG_SCRIPT_URL` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_اكاونت_وريجين` | `fastf1.internals.f1account.discovery.ACCOUNT_ORIGIN` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_IDP_وريجين` | `fastf1.internals.f1account.common.IDP_ORIGIN` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_TOKEN_URL` | `fastf1.internals.f1account.common.TOKEN_URL` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_USER_AGENT` | `fastf1.internals.f1account.common.USER_AGENT` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_اكاونت_وريجين` | `fastf1.internals.f1account.common.ACCOUNT_ORIGIN` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_اوثوريز_URL` | `fastf1.internals.f1account.common.AUTHORIZE_URL` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_ENV_باسورد` | `fastf1.internals.f1account.login.ENV_PASSWORD` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_ENV_وسيرنام` | `fastf1.internals.f1account.login.ENV_USERNAME` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_IDP_وريجين` | `fastf1.internals.f1account.login.IDP_ORIGIN` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_TOKEN_URL` | `fastf1.internals.f1account.login.TOKEN_URL` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_اوثوريز_URL` | `fastf1.internals.f1account.login.AUTHORIZE_URL` | ثابت |
| `فاستف_1_ينتيرنالس_ف_1_اكاونت_ليفيتيمينج_URL` | `fastf1.internals.f1account.LIVETIMING_URL` | ثابت |
