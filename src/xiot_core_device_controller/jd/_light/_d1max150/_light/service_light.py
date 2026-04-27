from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController


from .events.event_rest_alarm import EventRestAlarm

from .properties.property_on1 import PropertyOn1
from .properties.property_delay_time import PropertyDelayTime
from .properties.property_on3 import PropertyOn3
from .properties.property_brightness4 import PropertyBrightness4
from .properties.property_on5 import PropertyOn5
from .properties.property_brightness6 import PropertyBrightness6
from .properties.property_mode import PropertyMode
from .properties.property_on9 import PropertyOn9
from .properties.property_night_sleep_duration import PropertyNightSleepDuration
from .properties.property_human_detection import PropertyHumanDetection
from .properties.property_constant_illumination_brightness import PropertyConstantIlluminationBrightness
from .properties.property_study_mode_nap_duration import PropertyStudyModeNapDuration
from .properties.property_study_mode_duration import PropertyStudyModeDuration
from .properties.property_light_env_level import PropertyLightEnvLevel
from .properties.property_light_temperature import PropertyLightTemperature
from .properties.property_light_brightness import PropertyLightBrightness
from .properties.property_light_eml import PropertyLightEml
from .properties.property_child_lock import PropertyChildLock
from .properties.property_working_duration import PropertyWorkingDuration
from .properties.property_on22 import PropertyOn22
from .properties.property_brightness23 import PropertyBrightness23
from .properties.property_on24 import PropertyOn24

# 灯
class ServiceLight(ServiceController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:service:light:000007df:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyDelayTime.IID] = PropertyDelayTime()
        self.properties[PropertyOn3.IID] = PropertyOn3()
        self.properties[PropertyBrightness4.IID] = PropertyBrightness4()
        self.properties[PropertyOn5.IID] = PropertyOn5()
        self.properties[PropertyBrightness6.IID] = PropertyBrightness6()
        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyOn9.IID] = PropertyOn9()
        self.properties[PropertyNightSleepDuration.IID] = PropertyNightSleepDuration()
        self.properties[PropertyHumanDetection.IID] = PropertyHumanDetection()
        self.properties[PropertyConstantIlluminationBrightness.IID] = PropertyConstantIlluminationBrightness()
        self.properties[PropertyStudyModeNapDuration.IID] = PropertyStudyModeNapDuration()
        self.properties[PropertyStudyModeDuration.IID] = PropertyStudyModeDuration()
        self.properties[PropertyLightEnvLevel.IID] = PropertyLightEnvLevel()
        self.properties[PropertyLightTemperature.IID] = PropertyLightTemperature()
        self.properties[PropertyLightBrightness.IID] = PropertyLightBrightness()
        self.properties[PropertyLightEml.IID] = PropertyLightEml()
        self.properties[PropertyChildLock.IID] = PropertyChildLock()
        self.properties[PropertyWorkingDuration.IID] = PropertyWorkingDuration()
        self.properties[PropertyOn22.IID] = PropertyOn22()
        self.properties[PropertyBrightness23.IID] = PropertyBrightness23()
        self.properties[PropertyOn24.IID] = PropertyOn24()


        self.events[EventRestAlarm.IID] = EventRestAlarm()

    # 开关
    def property_on1_(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 关灯延时时间
    def property_delay_time_(self) -> PropertyDelayTime:
        return self.properties[PropertyDelayTime.IID] # type: ignore[no-any-return]

    # 上灯开关
    def property_on3_(self) -> PropertyOn3:
        return self.properties[PropertyOn3.IID] # type: ignore[no-any-return]

    # 上灯亮度
    def property_brightness4_(self) -> PropertyBrightness4:
        return self.properties[PropertyBrightness4.IID] # type: ignore[no-any-return]

    # 下灯开关
    def property_on5_(self) -> PropertyOn5:
        return self.properties[PropertyOn5.IID] # type: ignore[no-any-return]

    # 下灯亮度
    def property_brightness6_(self) -> PropertyBrightness6:
        return self.properties[PropertyBrightness6.IID] # type: ignore[no-any-return]

    # 模式
    def property_mode_(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 夜灯伴睡开关
    def property_on9_(self) -> PropertyOn9:
        return self.properties[PropertyOn9.IID] # type: ignore[no-any-return]

    # 夜灯伴睡时间
    def property_night_sleep_duration_(self) -> PropertyNightSleepDuration:
        return self.properties[PropertyNightSleepDuration.IID] # type: ignore[no-any-return]

    # 人体感应
    def property_human_detection_(self) -> PropertyHumanDetection:
        return self.properties[PropertyHumanDetection.IID] # type: ignore[no-any-return]

    # 恒照度
    def property_constant_illumination_brightness_(self) -> PropertyConstantIlluminationBrightness:
        return self.properties[PropertyConstantIlluminationBrightness.IID] # type: ignore[no-any-return]

    # 学习模式休息时间
    def property_study_mode_nap_duration_(self) -> PropertyStudyModeNapDuration:
        return self.properties[PropertyStudyModeNapDuration.IID] # type: ignore[no-any-return]

    # 学习模式时间
    def property_study_mode_duration_(self) -> PropertyStudyModeDuration:
        return self.properties[PropertyStudyModeDuration.IID] # type: ignore[no-any-return]

    # 光环境级别
    def property_light_env_level_(self) -> PropertyLightEnvLevel:
        return self.properties[PropertyLightEnvLevel.IID] # type: ignore[no-any-return]

    # 光环境色温
    def property_light_temperature_(self) -> PropertyLightTemperature:
        return self.properties[PropertyLightTemperature.IID] # type: ignore[no-any-return]

    # 光环境亮度
    def property_light_brightness_(self) -> PropertyLightBrightness:
        return self.properties[PropertyLightBrightness.IID] # type: ignore[no-any-return]

    # 光环境eml
    def property_light_eml_(self) -> PropertyLightEml:
        return self.properties[PropertyLightEml.IID] # type: ignore[no-any-return]

    # 童锁
    def property_child_lock_(self) -> PropertyChildLock:
        return self.properties[PropertyChildLock.IID] # type: ignore[no-any-return]

    # 工作时间
    def property_working_duration_(self) -> PropertyWorkingDuration:
        return self.properties[PropertyWorkingDuration.IID] # type: ignore[no-any-return]

    # 养护光开关
    def property_on22_(self) -> PropertyOn22:
        return self.properties[PropertyOn22.IID] # type: ignore[no-any-return]

    # 养护光亮度
    def property_brightness23_(self) -> PropertyBrightness23:
        return self.properties[PropertyBrightness23.IID] # type: ignore[no-any-return]

    # 番茄钟开关
    def property_on24_(self) -> PropertyOn24:
        return self.properties[PropertyOn24.IID] # type: ignore[no-any-return]



    # 休息报警
    def event_rest_alarm_(self) -> EventRestAlarm:
        return self.events[EventRestAlarm.IID] # type: ignore[no-any-return]

