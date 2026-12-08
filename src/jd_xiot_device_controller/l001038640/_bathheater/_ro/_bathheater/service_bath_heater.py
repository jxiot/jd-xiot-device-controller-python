from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_close import ActionClose


from .properties.property_on1 import PropertyOn1
from .properties.property_heating import PropertyHeating
from .properties.property_ventilation import PropertyVentilation
from .properties.property_blowing import PropertyBlowing
from .properties.property_drying import PropertyDrying
from .properties.property_comfort_bath import PropertyComfortBath
from .properties.property_target_temperature import PropertyTargetTemperature
from .properties.property_swing_mode import PropertySwingMode
from .properties.property_swing_angle_setting import PropertySwingAngleSetting
from .properties.property_current_swing_angle import PropertyCurrentSwingAngle
from .properties.property_ion_sterilization import PropertyIonSterilization
from .properties.property_delay_off import PropertyDelayOff
from .properties.property_delay_off_duration import PropertyDelayOffDuration
from .properties.property_odor_sensing import PropertyOdorSensing
from .properties.property_odor_sensing_level import PropertyOdorSensingLevel
from .properties.property_temperature import PropertyTemperature
from .properties.property_odor_status import PropertyOdorStatus
from .properties.property_on24 import PropertyOn24
from .properties.property_presence_status import PropertyPresenceStatus
from .properties.property_online_voice import PropertyOnlineVoice

# 浴霸
class ServiceBathHeater(ServiceController):
    IID: int = 1025
    TYPE: str = "urn:jd-spec:service:bath-heater:0001abcd:l001038640:ro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Bath Heater"
        self.description["zh-CN"] = "浴霸"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyHeating.IID] = PropertyHeating()
        self.properties[PropertyVentilation.IID] = PropertyVentilation()
        self.properties[PropertyBlowing.IID] = PropertyBlowing()
        self.properties[PropertyDrying.IID] = PropertyDrying()
        self.properties[PropertyComfortBath.IID] = PropertyComfortBath()
        self.properties[PropertyTargetTemperature.IID] = PropertyTargetTemperature()
        self.properties[PropertySwingMode.IID] = PropertySwingMode()
        self.properties[PropertySwingAngleSetting.IID] = PropertySwingAngleSetting()
        self.properties[PropertyCurrentSwingAngle.IID] = PropertyCurrentSwingAngle()
        self.properties[PropertyIonSterilization.IID] = PropertyIonSterilization()
        self.properties[PropertyDelayOff.IID] = PropertyDelayOff()
        self.properties[PropertyDelayOffDuration.IID] = PropertyDelayOffDuration()
        self.properties[PropertyOdorSensing.IID] = PropertyOdorSensing()
        self.properties[PropertyOdorSensingLevel.IID] = PropertyOdorSensingLevel()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyOdorStatus.IID] = PropertyOdorStatus()
        self.properties[PropertyOn24.IID] = PropertyOn24()
        self.properties[PropertyPresenceStatus.IID] = PropertyPresenceStatus()
        self.properties[PropertyOnlineVoice.IID] = PropertyOnlineVoice()

        self.actions[ActionClose.IID] = ActionClose()


    # 浴霸状态
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 取暖
    def property_heating(self) -> PropertyHeating:
        return self.properties[PropertyHeating.IID] # type: ignore[no-any-return]

    # 换气
    def property_ventilation(self) -> PropertyVentilation:
        return self.properties[PropertyVentilation.IID] # type: ignore[no-any-return]

    # 吹风
    def property_blowing(self) -> PropertyBlowing:
        return self.properties[PropertyBlowing.IID] # type: ignore[no-any-return]

    # 干燥
    def property_drying(self) -> PropertyDrying:
        return self.properties[PropertyDrying.IID] # type: ignore[no-any-return]

    # 安心沐浴
    def property_comfort_bath(self) -> PropertyComfortBath:
        return self.properties[PropertyComfortBath.IID] # type: ignore[no-any-return]

    # 目标温度
    def property_target_temperature(self) -> PropertyTargetTemperature:
        return self.properties[PropertyTargetTemperature.IID] # type: ignore[no-any-return]

    # 自由摆风
    def property_swing_mode(self) -> PropertySwingMode:
        return self.properties[PropertySwingMode.IID] # type: ignore[no-any-return]

    # 目标摆风角度
    def property_swing_angle_setting(self) -> PropertySwingAngleSetting:
        return self.properties[PropertySwingAngleSetting.IID] # type: ignore[no-any-return]

    # 当前摆风角度
    def property_current_swing_angle(self) -> PropertyCurrentSwingAngle:
        return self.properties[PropertyCurrentSwingAngle.IID] # type: ignore[no-any-return]

    # 离子除菌
    def property_ion_sterilization(self) -> PropertyIonSterilization:
        return self.properties[PropertyIonSterilization.IID] # type: ignore[no-any-return]

    # 延时关
    def property_delay_off(self) -> PropertyDelayOff:
        return self.properties[PropertyDelayOff.IID] # type: ignore[no-any-return]

    # 延时关时长
    def property_delay_off_duration(self) -> PropertyDelayOffDuration:
        return self.properties[PropertyDelayOffDuration.IID] # type: ignore[no-any-return]

    # 异味感应功能
    def property_odor_sensing(self) -> PropertyOdorSensing:
        return self.properties[PropertyOdorSensing.IID] # type: ignore[no-any-return]

    # 异味感应档位
    def property_odor_sensing_level(self) -> PropertyOdorSensingLevel:
        return self.properties[PropertyOdorSensingLevel.IID] # type: ignore[no-any-return]

    # 室内温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 异味状态
    def property_odor_status(self) -> PropertyOdorStatus:
        return self.properties[PropertyOdorStatus.IID] # type: ignore[no-any-return]

    # 蜂鸣器
    def property_on24(self) -> PropertyOn24:
        return self.properties[PropertyOn24.IID] # type: ignore[no-any-return]

    # 人感状态
    def property_presence_status(self) -> PropertyPresenceStatus:
        return self.properties[PropertyPresenceStatus.IID] # type: ignore[no-any-return]

    # 在线语音
    def property_online_voice(self) -> PropertyOnlineVoice:
        return self.properties[PropertyOnlineVoice.IID] # type: ignore[no-any-return]


    # 待机
    def action_close(self) -> ActionClose:
        return self.actions[ActionClose.IID] # type: ignore[no-any-return]


