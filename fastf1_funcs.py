"""مولّد تلقائياً — مكتبة fastf1 لـ APL.

مكتبة fastf1 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastf1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTF1_FUNCS = {
    "فاستف_1_ريق_ذاكرة_مؤقتة": "fastf1.req.Cache",
    "فاستف_1_ريق_ذاكرة_مؤقتة_ابي_ريكويست_غلاف": "fastf1.req.Cache.api_request_wrapper",
    "فاستف_1_ريق_ذاكرة_مؤقتة_احذف_ريسبونس": "fastf1.req.Cache.delete_response",
    "فاستف_1_ريق_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة": "fastf1.req.Cache.clear_cache",
    "فاستف_1_ريق_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_معلومات": "fastf1.req.Cache.get_cache_info",
    "فاستف_1_ريق_ذاكرة_مؤقتة_ديسابليد": "fastf1.req.Cache.disabled",
    "فاستف_1_ريق_ذاكرة_مؤقتة_ريكويستس_بوست": "fastf1.req.Cache.requests_post",
    "فاستف_1_ريق_ذاكرة_مؤقتة_ريكويستس_جلب": "fastf1.req.Cache.requests_get",
    "فاستف_1_ريق_ذاكرة_مؤقتة_سي_نمط": "fastf1.req.Cache.ci_mode",
    "فاستف_1_ريق_ذاكرة_مؤقتة_ضبط_ديسابليد": "fastf1.req.Cache.set_disabled",
    "فاستف_1_ريق_ذاكرة_مؤقتة_ضبط_ينابليد": "fastf1.req.Cache.set_enabled",
    "فاستف_1_ريق_ذاكرة_مؤقتة_كونفيجور": "fastf1.req.Cache.configure",
    "فاستف_1_ريق_ذاكرة_مؤقتة_وفلين_نمط": "fastf1.req.Cache.offline_mode",
    "فاستف_1_ريق_ذاكرة_مؤقتة_ينابل_ذاكرة_مؤقتة": "fastf1.req.Cache.enable_cache",
    "فاستف_1_كور_تيليميتري": "fastf1.core.Telemetry",
    "فاستف_1_كور_تيليميتري_أضف_تراك_ستاتوس": "fastf1.core.Telemetry.add_track_status",
    "فاستف_1_كور_تيليميتري_أضف_دريفير_اهيد": "fastf1.core.Telemetry.add_driver_ahead",
    "فاستف_1_كور_تيليميتري_أضف_ديستانك": "fastf1.core.Telemetry.add_distance",
    "فاستف_1_كور_تيليميتري_أضف_ديفيرينتيال_ديستانك": "fastf1.core.Telemetry.add_differential_distance",
    "فاستف_1_كور_تيليميتري_أضف_ريلاتيف_ديستانك": "fastf1.core.Telemetry.add_relative_distance",
    "فاستف_1_كور_تيليميتري_اربط": "fastf1.core.Telemetry.join",
    "فاستف_1_كور_تيليميتري_جلب_أول_نون_زيرو_وقت_فهرس": "fastf1.core.Telemetry.get_first_non_zero_time_index",
    "فاستف_1_كور_تيليميتري_ريجيستير_جديد_تشانيل": "fastf1.core.Telemetry.register_new_channel",
    "فاستف_1_كور_تيليميتري_ريسامبل_تشانيلس": "fastf1.core.Telemetry.resample_channels",
    "فاستف_1_كور_تيليميتري_شريحة_حسب_لاب": "fastf1.core.Telemetry.slice_by_lap",
    "فاستف_1_كور_تيليميتري_شريحة_حسب_ماسك": "fastf1.core.Telemetry.slice_by_mask",
    "فاستف_1_كور_تيليميتري_شريحة_حسب_وقت": "fastf1.core.Telemetry.slice_by_time",
    "فاستف_1_كور_تيليميتري_فيل_ميسينج": "fastf1.core.Telemetry.fill_missing",
    "فاستف_1_كور_تيليميتري_كالكولات_دريفير_اهيد": "fastf1.core.Telemetry.calculate_driver_ahead",
    "فاستف_1_كور_تيليميتري_كالكولات_ديفيرينتيال_ديستانك": "fastf1.core.Telemetry.calculate_differential_distance",
    "فاستف_1_كور_تيليميتري_ميرج": "fastf1.core.Telemetry.merge",
    "فاستف_1_كور_تيليميتري_ميرج_تشانيلس": "fastf1.core.Telemetry.merge_channels",
    "فاستف_1_كور_تيليميتري_ينتيجرات_ديستانك": "fastf1.core.Telemetry.integrate_distance",
    "فاستف_1_كور_دريفير_نتيجة": "fastf1.core.DriverResult",
    "فاستف_1_كور_سيسيون": "fastf1.core.Session",
    "فاستف_1_كور_سيسيون_جلب_دريفير": "fastf1.core.Session.get_driver",
    "فاستف_1_كور_سيسيون_جلب_سيركويت_معلومات": "fastf1.core.Session.get_circuit_info",
    "فاستف_1_كور_سيسيون_حمّل": "fastf1.core.Session.load",
    "فاستف_1_كور_سيسيون_ريسولتس": "fastf1.core.SessionResults",
    "فاستف_1_كور_لاب": "fastf1.core.Lap",
    "فاستف_1_كور_لاب_تيليميتري": "fastf1.core.Lap.telemetry",
    "فاستف_1_كور_لاب_جلب_بوس_بيانات": "fastf1.core.Lap.get_pos_data",
    "فاستف_1_كور_لاب_جلب_تيليميتري": "fastf1.core.Lap.get_telemetry",
    "فاستف_1_كور_لاب_جلب_كار_بيانات": "fastf1.core.Lap.get_car_data",
    "فاستف_1_كور_لاب_جلب_ويثير_بيانات": "fastf1.core.Lap.get_weather_data",
    "فاستف_1_كور_لابس": "fastf1.core.Laps",
    "فاستف_1_كور_لابس_اربط": "fastf1.core.Laps.join",
    "فاستف_1_كور_لابس_بيك_اكورات": "fastf1.core.Laps.pick_accurate",
    "فاستف_1_كور_لابس_بيك_بوكس_لابس": "fastf1.core.Laps.pick_box_laps",
    "فاستف_1_كور_لابس_بيك_تراك_ستاتوس": "fastf1.core.Laps.pick_track_status",
    "فاستف_1_كور_لابس_بيك_تير": "fastf1.core.Laps.pick_tyre",
    "فاستف_1_كور_لابس_بيك_تيم": "fastf1.core.Laps.pick_team",
    "فاستف_1_كور_لابس_بيك_تيمس": "fastf1.core.Laps.pick_teams",
    "فاستف_1_كور_لابس_بيك_دريفير": "fastf1.core.Laps.pick_driver",
    "فاستف_1_كور_لابس_بيك_دريفيرس": "fastf1.core.Laps.pick_drivers",
    "فاستف_1_كور_لابس_بيك_فاستيست": "fastf1.core.Laps.pick_fastest",
    "فاستف_1_كور_لابس_بيك_كومباوندس": "fastf1.core.Laps.pick_compounds",
    "فاستف_1_كور_لابس_بيك_كويكلابس": "fastf1.core.Laps.pick_quicklaps",
    "فاستف_1_كور_لابس_بيك_لاب": "fastf1.core.Laps.pick_lap",
    "فاستف_1_كور_لابس_بيك_لابس": "fastf1.core.Laps.pick_laps",
    "فاستف_1_كور_لابس_بيك_نوت_ديليتيد": "fastf1.core.Laps.pick_not_deleted",
    "فاستف_1_كور_لابس_بيك_و_بوكس": "fastf1.core.Laps.pick_wo_box",
    "فاستف_1_كور_لابس_تيليميتري": "fastf1.core.Laps.telemetry",
    "فاستف_1_كور_لابس_جلب_بوس_بيانات": "fastf1.core.Laps.get_pos_data",
    "فاستف_1_كور_لابس_جلب_تيليميتري": "fastf1.core.Laps.get_telemetry",
    "فاستف_1_كور_لابس_جلب_كار_بيانات": "fastf1.core.Laps.get_car_data",
    "فاستف_1_كور_لابس_جلب_ويثير_بيانات": "fastf1.core.Laps.get_weather_data",
    "فاستف_1_كور_لابس_قسّم_كواليفينج_سيسيونس": "fastf1.core.Laps.split_qualifying_sessions",
    "فاستف_1_كور_لابس_ميرج": "fastf1.core.Laps.merge",
    "فاستف_1_كور_لابس_يتيرلابس": "fastf1.core.Laps.iterlaps",
    "فاستف_1_لوجير_تسجيل_ماناجير": "fastf1.logger.LoggingManager",
    "فاستف_1_لوجير_تسجيل_ماناجير_جلب_تشيلد": "fastf1.logger.LoggingManager.get_child",
    "فاستف_1_لوجير_تسجيل_ماناجير_ضبط_ليفيل": "fastf1.logger.LoggingManager.set_level",
    "فاستف_1_لوجير_جلب_لوجير": "fastf1.logger.get_logger",
    "فاستف_1_لوجير_سوفت_يكسيبتيونس": "fastf1.logger.soft_exceptions",
    "فاستف_1_لوجير_ضبط_سجل_ليفيل": "fastf1.logger.set_log_level",
    "فاستف_1_ليجاسي_ينجيكت_دريفير_اهيد": "fastf1.legacy.inject_driver_ahead",
    "فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات": "fastf1.livetiming.data.LiveTimingData",
    "فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات_جلب": "fastf1.livetiming.data.LiveTimingData.get",
    "فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات_حمّل": "fastf1.livetiming.data.LiveTimingData.load",
    "فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات_قائمة_كاتيجوريس": "fastf1.livetiming.data.LiveTimingData.list_categories",
    "فاستف_1_ليفيتيمينج_بيانات_ليف_تيمينج_بيانات_يملك": "fastf1.livetiming.data.LiveTimingData.has",
    "فاستف_1_ليفيتيمينج_كلينت_سيجنال_R_كلينت": "fastf1.livetiming.client.SignalRClient",
    "فاستف_1_ليفيتيمينج_كلينت_سيجنال_R_كلينت_اسينك_بدء": "fastf1.livetiming.client.SignalRClient.async_start",
    "فاستف_1_ليفيتيمينج_كلينت_سيجنال_R_كلينت_بدء": "fastf1.livetiming.client.SignalRClient.start",
    "فاستف_1_ليفيتيمينج_كلينت_ميساجيس_فروم_راو": "fastf1.livetiming.client.messages_from_raw",
    "فاستف_1_مفابي_ابي_جلب_سيركويت": "fastf1.mvapi.api.get_circuit",
    "فاستف_1_مفابي_بيانات_جلب_سيركويت_معلومات": "fastf1.mvapi.data.get_circuit_info",
    "فاستف_1_مفابي_بيانات_سيركويت_معلومات": "fastf1.mvapi.data.CircuitInfo",
    "فاستف_1_مفابي_بيانات_سيركويت_معلومات_أضف_ماركير_ديستانك": "fastf1.mvapi.data.CircuitInfo.add_marker_distance",
    "فاستف_1_وتيلس_إلى_تاريخ_ووقت": "fastf1.utils.to_datetime",
    "فاستف_1_وتيلس_إلى_فرق_زمني": "fastf1.utils.to_timedelta",
    "فاستف_1_وتيلس_ريكورسيف_قاموس_جلب": "fastf1.utils.recursive_dict_get",
    "فاستف_1_يرجاست_ستروكتور_تاريخ_فروم_يرجاست": "fastf1.ergast.structure.date_from_ergast",
    "فاستف_1_يرجاست_ستروكتور_ساف_صحيح": "fastf1.ergast.structure.save_int",
    "فاستف_1_يرجاست_ستروكتور_ساف_عشري": "fastf1.ergast.structure.save_float",
    "فاستف_1_يرجاست_ستروكتور_فرق_زمني_فروم_يرجاست": "fastf1.ergast.structure.timedelta_from_ergast",
    "فاستف_1_يرجاست_ستروكتور_وقت_فروم_يرجاست": "fastf1.ergast.structure.time_from_ergast",
    "فاستف_1_يرجاست_سفينكس_ابي_مابينج_ديريكتيف": "fastf1.ergast.sphinx.ApiMappingDirective",
    "فاستف_1_يرجاست_سفينكس_ابي_مابينج_ديريكتيف_شغّل": "fastf1.ergast.sphinx.ApiMappingDirective.run",
    "فاستف_1_يرجاست_سفينكس_سيتوب": "fastf1.ergast.sphinx.setup",
    "فاستف_1_يرجاست_ليجاسي_فيتش_ريسولتس": "fastf1.ergast.legacy.fetch_results",
    "فاستف_1_يرجاست_ليجاسي_فيتش_سيسون": "fastf1.ergast.legacy.fetch_season",
    "فاستف_1_يرجاست_ليجاسي_فيتش_يوم": "fastf1.ergast.legacy.fetch_day",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست": "fastf1.ergast.interface.Ergast",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_بيت_ستوبس": "fastf1.ergast.interface.Ergast.get_pit_stops",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_دريفير_ستاندينجس": "fastf1.ergast.interface.Ergast.get_driver_standings",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_دريفير_معلومات": "fastf1.ergast.interface.Ergast.get_driver_info",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_راك_ريسولتس": "fastf1.ergast.interface.Ergast.get_race_results",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_راك_ستشيدول": "fastf1.ergast.interface.Ergast.get_race_schedule",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_سبرينت_ريسولتس": "fastf1.ergast.interface.Ergast.get_sprint_results",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_سيركويتس": "fastf1.ergast.interface.Ergast.get_circuits",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_سيسونس": "fastf1.ergast.interface.Ergast.get_seasons",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_فينيشينج_ستاتوس": "fastf1.ergast.interface.Ergast.get_finishing_status",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_كواليفينج_ريسولتس": "fastf1.ergast.interface.Ergast.get_qualifying_results",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_كونستروكتور_ستاندينجس": "fastf1.ergast.interface.Ergast.get_constructor_standings",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_كونستروكتور_معلومات": "fastf1.ergast.interface.Ergast.get_constructor_info",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_جلب_لاب_تيميس": "fastf1.ergast.interface.Ergast.get_lap_times",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_راو_ريسبونس": "fastf1.ergast.interface.ErgastRawResponse",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_ريسبونس_ميكسين": "fastf1.ergast.interface.ErgastResponseMixin",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_ريسبونس_ميكسين_جلب_التالي_نتيجة_باج": "fastf1.ergast.interface.ErgastResponseMixin.get_next_result_page",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_ريسبونس_ميكسين_جلب_بريف_نتيجة_باج": "fastf1.ergast.interface.ErgastResponseMixin.get_prev_result_page",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_سيمبل_ريسبونس": "fastf1.ergast.interface.ErgastSimpleResponse",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_مولتي_ريسبونس": "fastf1.ergast.interface.ErgastMultiResponse",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_نتيجة_سيريس": "fastf1.ergast.interface.ErgastResultSeries",
    "فاستف_1_يرجاست_ينتيرفاك_يرجاست_نتيجة_فرام": "fastf1.ergast.interface.ErgastResultFrame",
    "فاستف_1_يفينتس_جلب_تيستينج_سيسيون": "fastf1.events.get_testing_session",
    "فاستف_1_يفينتس_جلب_تيستينج_يفينت": "fastf1.events.get_testing_event",
    "فاستف_1_يفينتس_جلب_سيسيون": "fastf1.events.get_session",
    "فاستف_1_يفينتس_جلب_يفينت": "fastf1.events.get_event",
    "فاستف_1_يفينتس_جلب_يفينت_ستشيدول": "fastf1.events.get_event_schedule",
    "فاستف_1_يفينتس_جلب_يفينتس_ريمينينج": "fastf1.events.get_events_remaining",
    "فاستف_1_يفينتس_يفينت": "fastf1.events.Event",
    "فاستف_1_يفينتس_يفينت_جلب_براكتيك": "fastf1.events.Event.get_practice",
    "فاستف_1_يفينتس_يفينت_جلب_راك": "fastf1.events.Event.get_race",
    "فاستف_1_يفينتس_يفينت_جلب_سبرينت": "fastf1.events.Event.get_sprint",
    "فاستف_1_يفينتس_يفينت_جلب_سبرينت_شوتاوت": "fastf1.events.Event.get_sprint_shootout",
    "فاستف_1_يفينتس_يفينت_جلب_سبرينت_كواليفينج": "fastf1.events.Event.get_sprint_qualifying",
    "فاستف_1_يفينتس_يفينت_جلب_سيسيون": "fastf1.events.Event.get_session",
    "فاستف_1_يفينتس_يفينت_جلب_سيسيون_اسم": "fastf1.events.Event.get_session_name",
    "فاستف_1_يفينتس_يفينت_جلب_سيسيون_تاريخ": "fastf1.events.Event.get_session_date",
    "فاستف_1_يفينتس_يفينت_جلب_كواليفينج": "fastf1.events.Event.get_qualifying",
    "فاستف_1_يفينتس_يفينت_ستشيدول": "fastf1.events.EventSchedule",
    "فاستف_1_يفينتس_يفينت_ستشيدول_جلب_يفينت_حسب_اسم": "fastf1.events.EventSchedule.get_event_by_name",
    "فاستف_1_يفينتس_يفينت_ستشيدول_جلب_يفينت_حسب_راوند": "fastf1.events.EventSchedule.get_event_by_round",
    "فاستف_1_يفينتس_يفينت_ستشيدول_هل_تيستينج": "fastf1.events.EventSchedule.is_testing",
    "فاستف_1_يفينتس_يفينت_هل_تيستينج": "fastf1.events.Event.is_testing",
    "فاستف_1_يكسيبتيونس_F_1_اوث_خطأ": "fastf1.exceptions.F1AuthError",
    "فاستف_1_يكسيبتيونس_بيانات_نوت_لوديد_خطأ": "fastf1.exceptions.DataNotLoadedError",
    "فاستف_1_يكسيبتيونس_فاست_F_1_كريتيكال_خطأ": "fastf1.exceptions.FastF1CriticalError",
    "فاستف_1_يكسيبتيونس_فوزي_طابق_خطأ": "fastf1.exceptions.FuzzyMatchError",
    "فاستف_1_يكسيبتيونس_معدل_حد_يكسيديد_خطأ": "fastf1.exceptions.RateLimitExceededError",
    "فاستف_1_يكسيبتيونس_نو_لاب_بيانات_خطأ": "fastf1.exceptions.NoLapDataError",
    "فاستف_1_يكسيبتيونس_يرجاست_جسون_خطأ": "fastf1.exceptions.ErgastJsonError",
    "فاستف_1_يكسيبتيونس_يرجاست_خطأ": "fastf1.exceptions.ErgastError",
    "فاستف_1_يكسيبتيونس_يرجاست_ينفاليد_ريكويست_خطأ": "fastf1.exceptions.ErgastInvalidRequestError",
    "فاستف_1_ينتيرنالس_بارسينج_هيلبيرس_إلى_تاريخ_ووقت": "fastf1.internals.parsing_helpers.to_datetime",
    "فاستف_1_ينتيرنالس_بارسينج_هيلبيرس_إلى_فرق_زمني": "fastf1.internals.parsing_helpers.to_timedelta",
    "فاستف_1_ينتيرنالس_بارسينج_هيلبيرس_ريكورسيف_قاموس_جلب": "fastf1.internals.parsing_helpers.recursive_dict_get",
    "فاستف_1_ينتيرنالس_بانداس_أساس_أساس_بيانات_فرام": "fastf1.internals.pandas_base.BaseDataFrame",
    "فاستف_1_ينتيرنالس_بانداس_أساس_أساس_سيريس": "fastf1.internals.pandas_base.BaseSeries",
    "فاستف_1_ينتيرنالس_بانداس_يكستينسيونس_إنشاء_دف_فاست": "fastf1.internals.pandas_extensions.create_df_fast",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_امسح_توكين": "fastf1.internals.f1account.clear_token",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_بروسير_لوجين_بروسير": "fastf1.internals.f1account.browser.login_browser",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ترانسبورت_ليفيتيمينج_اوث_ادابتير": "fastf1.internals.f1account.transport.LivetimingAuthAdapter",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ترانسبورت_ليفيتيمينج_اوث_ادابتير_سيند": "fastf1.internals.f1account.transport.LivetimingAuthAdapter.send",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير": "fastf1.internals.f1account.tokens.TokenManager",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_امسح": "fastf1.internals.f1account.tokens.TokenManager.clear",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_جلب": "fastf1.internals.f1account.tokens.TokenManager.get",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_جلب_ستوريد": "fastf1.internals.f1account.tokens.TokenManager.get_stored",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_ستور": "fastf1.internals.f1account.tokens.TokenManager.store",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_سوبسكريبتيون_توكين": "fastf1.internals.f1account.tokens.SubscriptionToken",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_سوبسكريبتيون_توكين_فروم_جوت": "fastf1.internals.f1account.tokens.SubscriptionToken.from_jwt",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_سوبسكريبتيون_توكين_هل_فاليد": "fastf1.internals.f1account.tokens.SubscriptionToken.is_valid",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_جلب_اوث_ميثود": "fastf1.internals.f1account.get_auth_method",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_جلب_توكين": "fastf1.internals.f1account.get_token",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_اوث_إعداد": "fastf1.internals.f1account.discovery.AuthConfig",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_بارس_فرونتيند_إعداد": "fastf1.internals.f1account.discovery.parse_frontend_config",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_فيتش_إعداد": "fastf1.internals.f1account.discovery.fetch_config",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ضبط_اوث_ميثود": "fastf1.internals.f1account.set_auth_method",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_افتراضي_لوجين": "fastf1.internals.f1account.login.default_login",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_لوجين": "fastf1.internals.f1account.login.login",
    "فاستف_1_ينتيرنالس_فوزي_فوزي_ماتشير": "fastf1.internals.fuzzy.fuzzy_matcher",
}

FASTF1_CONSTS = {
    "فاستف_1_ريق_ليفيتيمينج_URL": "fastf1.req.LIVETIMING_URL",
    "فاستف_1_كور_تيليميتري_تيليميتري_فريكوينسي": "fastf1.core.Telemetry.TELEMETRY_FREQUENCY",
    "فاستف_1_كور_لابس_كويكلاب_ثريشولد": "fastf1.core.Laps.QUICKLAP_THRESHOLD",
    "فاستف_1_ليجاسي_ريفيرينك_LAP_ريسولوتيون": "fastf1.legacy.REFERENCE_LAP_RESOLUTION",
    "فاستف_1_مفابي_ابي_HOST": "fastf1.mvapi.api.HOST",
    "فاستف_1_مفابي_ابي_PROTO": "fastf1.mvapi.api.PROTO",
    "فاستف_1_يرجاست_ينتيرفاك_BASE_URL": "fastf1.ergast.interface.BASE_URL",
    "فاستف_1_يرجاست_ينتيرفاك_مهلة": "fastf1.ergast.interface.TIMEOUT",
    "فاستف_1_ينتيرنالس_بانداس_يكستينسيونس_إنشاء_DF_FAST": "fastf1.internals.pandas_extensions.CREATE_DF_FAST",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ENV_AUTH_ميثود": "fastf1.internals.f1account.ENV_AUTH_METHOD",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_بروسير_JWKS_URL": "fastf1.internals.f1account.browser.JWKS_URL",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_بروسير_LOGIN_URL": "fastf1.internals.f1account.browser.LOGIN_URL",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ترانسبورت_ليفيتيمينج_URL": "fastf1.internals.f1account.transport.LIVETIMING_URL",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_توكين_ماناجير_فيرسيون": "fastf1.internals.f1account.tokens.TokenManager.VERSION",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_توكينس_يكسبيري_مارجين": "fastf1.internals.f1account.tokens.EXPIRY_MARGIN",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_إعداد_سكريبت_URL": "fastf1.internals.f1account.discovery.CONFIG_SCRIPT_URL",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ديسكوفيري_اكاونت_وريجين": "fastf1.internals.f1account.discovery.ACCOUNT_ORIGIN",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_IDP_وريجين": "fastf1.internals.f1account.common.IDP_ORIGIN",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_TOKEN_URL": "fastf1.internals.f1account.common.TOKEN_URL",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_USER_AGENT": "fastf1.internals.f1account.common.USER_AGENT",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_اكاونت_وريجين": "fastf1.internals.f1account.common.ACCOUNT_ORIGIN",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_كومون_اوثوريز_URL": "fastf1.internals.f1account.common.AUTHORIZE_URL",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_ENV_باسورد": "fastf1.internals.f1account.login.ENV_PASSWORD",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_ENV_وسيرنام": "fastf1.internals.f1account.login.ENV_USERNAME",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_IDP_وريجين": "fastf1.internals.f1account.login.IDP_ORIGIN",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_TOKEN_URL": "fastf1.internals.f1account.login.TOKEN_URL",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_لوجين_اوثوريز_URL": "fastf1.internals.f1account.login.AUTHORIZE_URL",
    "فاستف_1_ينتيرنالس_ف_1_اكاونت_ليفيتيمينج_URL": "fastf1.internals.f1account.LIVETIMING_URL",
}

IMPORT_MODULES = ['fastf1', 'fastf1.core', 'fastf1.ergast.interface', 'fastf1.ergast.legacy', 'fastf1.ergast.sphinx', 'fastf1.ergast.structure', 'fastf1.events', 'fastf1.exceptions', 'fastf1.internals.f1account', 'fastf1.internals.f1account.browser', 'fastf1.internals.f1account.common', 'fastf1.internals.f1account.discovery', 'fastf1.internals.f1account.login', 'fastf1.internals.f1account.tokens', 'fastf1.internals.f1account.transport', 'fastf1.internals.fuzzy', 'fastf1.internals.pandas_base', 'fastf1.internals.pandas_extensions', 'fastf1.internals.parsing_helpers', 'fastf1.legacy', 'fastf1.livetiming.client', 'fastf1.livetiming.data', 'fastf1.logger', 'fastf1.mvapi.api', 'fastf1.mvapi.data', 'fastf1.req', 'fastf1.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fastf1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTF1_HELP = [
    "# fastf1 - مكتبة fastf1 للغة APL",
]

_FASTF1_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastf1_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTF1_CONSTS:
        return FASTF1_CONSTS[word]
    if word in FASTF1_FUNCS:
        return FASTF1_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTF1_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTF1_TOKEN.sub(_fastf1_replace, text)
