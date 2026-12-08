from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_start_cooking import ActionStartCooking
from .actions.action_pause_cooking import ActionPauseCooking


from .properties.property_on import PropertyOn
from .properties.property_working_status import PropertyWorkingStatus
from .properties.property_cooking_mode import PropertyCookingMode
from .properties.property_temperature4 import PropertyTemperature4
from .properties.property_temperature5 import PropertyTemperature5
from .properties.property_fan_on import PropertyFanOn
from .properties.property_cooking_duration import PropertyCookingDuration
from .properties.property_heating_enable import PropertyHeatingEnable

# 电烤箱
class ServiceOven(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:oven:00000002:changdi:tc42w2j:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Oven"
        self.description["zh-CN"] = "电烤箱"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyWorkingStatus.IID] = PropertyWorkingStatus()
        self.properties[PropertyCookingMode.IID] = PropertyCookingMode()
        self.properties[PropertyTemperature4.IID] = PropertyTemperature4()
        self.properties[PropertyTemperature5.IID] = PropertyTemperature5()
        self.properties[PropertyFanOn.IID] = PropertyFanOn()
        self.properties[PropertyCookingDuration.IID] = PropertyCookingDuration()
        self.properties[PropertyHeatingEnable.IID] = PropertyHeatingEnable()

        self.actions[ActionStartCooking.IID] = ActionStartCooking()
        self.actions[ActionPauseCooking.IID] = ActionPauseCooking()


    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 工作状态
    def property_working_status(self) -> PropertyWorkingStatus:
        return self.properties[PropertyWorkingStatus.IID] # type: ignore[no-any-return]

    # 烹饪模式
    def property_cooking_mode(self) -> PropertyCookingMode:
        return self.properties[PropertyCookingMode.IID] # type: ignore[no-any-return]

    # 上腔设置温度
    def property_temperature4(self) -> PropertyTemperature4:
        return self.properties[PropertyTemperature4.IID] # type: ignore[no-any-return]

    # 下腔设置温度
    def property_temperature5(self) -> PropertyTemperature5:
        return self.properties[PropertyTemperature5.IID] # type: ignore[no-any-return]

    # 风机开关
    def property_fan_on(self) -> PropertyFanOn:
        return self.properties[PropertyFanOn.IID] # type: ignore[no-any-return]

    # 烹饪时间
    def property_cooking_duration(self) -> PropertyCookingDuration:
        return self.properties[PropertyCookingDuration.IID] # type: ignore[no-any-return]

    # 加热使能
    def property_heating_enable(self) -> PropertyHeatingEnable:
        return self.properties[PropertyHeatingEnable.IID] # type: ignore[no-any-return]


    # 开始烹饪
    def action_start_cooking(self) -> ActionStartCooking:
        return self.actions[ActionStartCooking.IID] # type: ignore[no-any-return]

    # 暂停烹饪
    def action_pause_cooking(self) -> ActionPauseCooking:
        return self.actions[ActionPauseCooking.IID] # type: ignore[no-any-return]


