from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController


from .events.rest_alarm import RestAlarm

from .properties.on1 import On1
from .properties.delay_time import DelayTime
from .properties.on3 import On3
from .properties.brightness4 import Brightness4
from .properties.on5 import On5
from .properties.brightness6 import Brightness6
from .properties.mode import Mode
from .properties.on9 import On9
from .properties.night_sleep_duration import NightSleepDuration
from .properties.human_detection import HumanDetection
from .properties.constant_illumination_brightness import ConstantIlluminationBrightness
from .properties.study_mode_nap_duration import StudyModeNapDuration
from .properties.study_mode_duration import StudyModeDuration
from .properties.light_env_level import LightEnvLevel
from .properties.light_temperature import LightTemperature
from .properties.light_brightness import LightBrightness
from .properties.light_eml import LightEml
from .properties.child_lock import ChildLock
from .properties.working_duration import WorkingDuration
from .properties.on22 import On22
from .properties.brightness23 import Brightness23
from .properties.on24 import On24

# 灯
class Light(ServiceController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:service:light:000007df:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[On1.IID] = On1()
        self.properties[DelayTime.IID] = DelayTime()
        self.properties[On3.IID] = On3()
        self.properties[Brightness4.IID] = Brightness4()
        self.properties[On5.IID] = On5()
        self.properties[Brightness6.IID] = Brightness6()
        self.properties[Mode.IID] = Mode()
        self.properties[On9.IID] = On9()
        self.properties[NightSleepDuration.IID] = NightSleepDuration()
        self.properties[HumanDetection.IID] = HumanDetection()
        self.properties[ConstantIlluminationBrightness.IID] = ConstantIlluminationBrightness()
        self.properties[StudyModeNapDuration.IID] = StudyModeNapDuration()
        self.properties[StudyModeDuration.IID] = StudyModeDuration()
        self.properties[LightEnvLevel.IID] = LightEnvLevel()
        self.properties[LightTemperature.IID] = LightTemperature()
        self.properties[LightBrightness.IID] = LightBrightness()
        self.properties[LightEml.IID] = LightEml()
        self.properties[ChildLock.IID] = ChildLock()
        self.properties[WorkingDuration.IID] = WorkingDuration()
        self.properties[On22.IID] = On22()
        self.properties[Brightness23.IID] = Brightness23()
        self.properties[On24.IID] = On24()


        self.events[RestAlarm.IID] = RestAlarm()

    # 开关
    def on1_(self) -> On1:
        return self.properties[On1.IID] # type: ignore[no-any-return]

    # 关灯延时时间
    def delay_time_(self) -> DelayTime:
        return self.properties[DelayTime.IID] # type: ignore[no-any-return]

    # 上灯开关
    def on3_(self) -> On3:
        return self.properties[On3.IID] # type: ignore[no-any-return]

    # 上灯亮度
    def brightness4_(self) -> Brightness4:
        return self.properties[Brightness4.IID] # type: ignore[no-any-return]

    # 下灯开关
    def on5_(self) -> On5:
        return self.properties[On5.IID] # type: ignore[no-any-return]

    # 下灯亮度
    def brightness6_(self) -> Brightness6:
        return self.properties[Brightness6.IID] # type: ignore[no-any-return]

    # 模式
    def mode_(self) -> Mode:
        return self.properties[Mode.IID] # type: ignore[no-any-return]

    # 夜灯伴睡开关
    def on9_(self) -> On9:
        return self.properties[On9.IID] # type: ignore[no-any-return]

    # 夜灯伴睡时间
    def night_sleep_duration_(self) -> NightSleepDuration:
        return self.properties[NightSleepDuration.IID] # type: ignore[no-any-return]

    # 人体感应
    def human_detection_(self) -> HumanDetection:
        return self.properties[HumanDetection.IID] # type: ignore[no-any-return]

    # 恒照度
    def constant_illumination_brightness_(self) -> ConstantIlluminationBrightness:
        return self.properties[ConstantIlluminationBrightness.IID] # type: ignore[no-any-return]

    # 学习模式休息时间
    def study_mode_nap_duration_(self) -> StudyModeNapDuration:
        return self.properties[StudyModeNapDuration.IID] # type: ignore[no-any-return]

    # 学习模式时间
    def study_mode_duration_(self) -> StudyModeDuration:
        return self.properties[StudyModeDuration.IID] # type: ignore[no-any-return]

    # 光环境级别
    def light_env_level_(self) -> LightEnvLevel:
        return self.properties[LightEnvLevel.IID] # type: ignore[no-any-return]

    # 光环境色温
    def light_temperature_(self) -> LightTemperature:
        return self.properties[LightTemperature.IID] # type: ignore[no-any-return]

    # 光环境亮度
    def light_brightness_(self) -> LightBrightness:
        return self.properties[LightBrightness.IID] # type: ignore[no-any-return]

    # 光环境eml
    def light_eml_(self) -> LightEml:
        return self.properties[LightEml.IID] # type: ignore[no-any-return]

    # 童锁
    def child_lock_(self) -> ChildLock:
        return self.properties[ChildLock.IID] # type: ignore[no-any-return]

    # 工作时间
    def working_duration_(self) -> WorkingDuration:
        return self.properties[WorkingDuration.IID] # type: ignore[no-any-return]

    # 养护光开关
    def on22_(self) -> On22:
        return self.properties[On22.IID] # type: ignore[no-any-return]

    # 养护光亮度
    def brightness23_(self) -> Brightness23:
        return self.properties[Brightness23.IID] # type: ignore[no-any-return]

    # 番茄钟开关
    def on24_(self) -> On24:
        return self.properties[On24.IID] # type: ignore[no-any-return]



    # 休息报警
    def rest_alarm_(self) -> RestAlarm:
        return self.events[RestAlarm.IID] # type: ignore[no-any-return]

