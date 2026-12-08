from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_wind_speed_adjust import ActionWindSpeedAdjust
from .actions.action_switch_temporary_disinfection import ActionSwitchTemporaryDisinfection


from .properties.property_on1 import PropertyOn1
from .properties.property_wind_speed_adjustment import PropertyWindSpeedAdjustment
from .properties.property_intelligent_sterilization_switch import PropertyIntelligentSterilizationSwitch
from .properties.property_sterilization_duration import PropertySterilizationDuration
from .properties.property_duration import PropertyDuration
from .properties.property_on8 import PropertyOn8
from .properties.property_sterilization_duration_remain import PropertySterilizationDurationRemain

# 空气消毒器
class ServiceAirSterilizerControl(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:air-sterilizer-control:00000001:shinva:space-y-d60-n1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Air Sterilizer Control"
        self.description["zh-CN"] = "空气消毒器"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyWindSpeedAdjustment.IID] = PropertyWindSpeedAdjustment()
        self.properties[PropertyIntelligentSterilizationSwitch.IID] = PropertyIntelligentSterilizationSwitch()
        self.properties[PropertySterilizationDuration.IID] = PropertySterilizationDuration()
        self.properties[PropertyDuration.IID] = PropertyDuration()
        self.properties[PropertyOn8.IID] = PropertyOn8()
        self.properties[PropertySterilizationDurationRemain.IID] = PropertySterilizationDurationRemain()

        self.actions[ActionWindSpeedAdjust.IID] = ActionWindSpeedAdjust()
        self.actions[ActionSwitchTemporaryDisinfection.IID] = ActionSwitchTemporaryDisinfection()


    # 开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 风速调节
    def property_wind_speed_adjustment(self) -> PropertyWindSpeedAdjustment:
        return self.properties[PropertyWindSpeedAdjustment.IID] # type: ignore[no-any-return]

    # 智能消毒开关
    def property_intelligent_sterilization_switch(self) -> PropertyIntelligentSterilizationSwitch:
        return self.properties[PropertyIntelligentSterilizationSwitch.IID] # type: ignore[no-any-return]

    # 临时消毒
    def property_sterilization_duration(self) -> PropertySterilizationDuration:
        return self.properties[PropertySterilizationDuration.IID] # type: ignore[no-any-return]

    # 累积使用时长
    def property_duration(self) -> PropertyDuration:
        return self.properties[PropertyDuration.IID] # type: ignore[no-any-return]

    # 童锁
    def property_on8(self) -> PropertyOn8:
        return self.properties[PropertyOn8.IID] # type: ignore[no-any-return]

    # 临时消毒剩余时长
    def property_sterilization_duration_remain(self) -> PropertySterilizationDurationRemain:
        return self.properties[PropertySterilizationDurationRemain.IID] # type: ignore[no-any-return]


    # 切换风速
    def action_wind_speed_adjust(self) -> ActionWindSpeedAdjust:
        return self.actions[ActionWindSpeedAdjust.IID] # type: ignore[no-any-return]

    # 切换临时消毒档位
    def action_switch_temporary_disinfection(self) -> ActionSwitchTemporaryDisinfection:
        return self.actions[ActionSwitchTemporaryDisinfection.IID] # type: ignore[no-any-return]


