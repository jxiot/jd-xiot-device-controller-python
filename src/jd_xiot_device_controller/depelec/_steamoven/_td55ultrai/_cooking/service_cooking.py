from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_stop_cooking import ActionStopCooking
from .actions.action_pause_cooking import ActionPauseCooking
from .actions.action_resume_cooking import ActionResumeCooking


from .properties.property_on1 import PropertyOn1
from .properties.property_child_lock import PropertyChildLock
from .properties.property_duration3 import PropertyDuration3
from .properties.property_temperature4 import PropertyTemperature4
from .properties.property_temperature5 import PropertyTemperature5
from .properties.property_level import PropertyLevel
from .properties.property_duration7 import PropertyDuration7
from .properties.property_on8 import PropertyOn8
from .properties.property_cooking_mode import PropertyCookingMode
from .properties.property_cooking_state import PropertyCookingState
from .properties.property_on11 import PropertyOn11
from .properties.property_temperature12 import PropertyTemperature12
from .properties.property_temperature13 import PropertyTemperature13
from .properties.property_duration14 import PropertyDuration14
from .properties.property_duration15 import PropertyDuration15

# 烹饪
class ServiceCooking(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:cooking:00000003:depelec:td55ultrai:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Cooking"
        self.description["zh-CN"] = "烹饪"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyChildLock.IID] = PropertyChildLock()
        self.properties[PropertyDuration3.IID] = PropertyDuration3()
        self.properties[PropertyTemperature4.IID] = PropertyTemperature4()
        self.properties[PropertyTemperature5.IID] = PropertyTemperature5()
        self.properties[PropertyLevel.IID] = PropertyLevel()
        self.properties[PropertyDuration7.IID] = PropertyDuration7()
        self.properties[PropertyOn8.IID] = PropertyOn8()
        self.properties[PropertyCookingMode.IID] = PropertyCookingMode()
        self.properties[PropertyCookingState.IID] = PropertyCookingState()
        self.properties[PropertyOn11.IID] = PropertyOn11()
        self.properties[PropertyTemperature12.IID] = PropertyTemperature12()
        self.properties[PropertyTemperature13.IID] = PropertyTemperature13()
        self.properties[PropertyDuration14.IID] = PropertyDuration14()
        self.properties[PropertyDuration15.IID] = PropertyDuration15()

        self.actions[ActionStopCooking.IID] = ActionStopCooking()
        self.actions[ActionPauseCooking.IID] = ActionPauseCooking()
        self.actions[ActionResumeCooking.IID] = ActionResumeCooking()


    # 开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 童锁
    def property_child_lock(self) -> PropertyChildLock:
        return self.properties[PropertyChildLock.IID] # type: ignore[no-any-return]

    # 烹饪时间
    def property_duration3(self) -> PropertyDuration3:
        return self.properties[PropertyDuration3.IID] # type: ignore[no-any-return]

    # 烹饪上腔温度
    def property_temperature4(self) -> PropertyTemperature4:
        return self.properties[PropertyTemperature4.IID] # type: ignore[no-any-return]

    # 烹饪下腔温度
    def property_temperature5(self) -> PropertyTemperature5:
        return self.properties[PropertyTemperature5.IID] # type: ignore[no-any-return]

    # 蒸汽档位
    def property_level(self) -> PropertyLevel:
        return self.properties[PropertyLevel.IID] # type: ignore[no-any-return]

    # 预约时间
    def property_duration7(self) -> PropertyDuration7:
        return self.properties[PropertyDuration7.IID] # type: ignore[no-any-return]

    # 水箱开关
    def property_on8(self) -> PropertyOn8:
        return self.properties[PropertyOn8.IID] # type: ignore[no-any-return]

    # 烹饪模式
    def property_cooking_mode(self) -> PropertyCookingMode:
        return self.properties[PropertyCookingMode.IID] # type: ignore[no-any-return]

    # 烹饪状态
    def property_cooking_state(self) -> PropertyCookingState:
        return self.properties[PropertyCookingState.IID] # type: ignore[no-any-return]

    # 开门状态
    def property_on11(self) -> PropertyOn11:
        return self.properties[PropertyOn11.IID] # type: ignore[no-any-return]

    # 当前烹饪上腔温度
    def property_temperature12(self) -> PropertyTemperature12:
        return self.properties[PropertyTemperature12.IID] # type: ignore[no-any-return]

    # 当前烹饪下腔温度
    def property_temperature13(self) -> PropertyTemperature13:
        return self.properties[PropertyTemperature13.IID] # type: ignore[no-any-return]

    # 预约剩余时间
    def property_duration14(self) -> PropertyDuration14:
        return self.properties[PropertyDuration14.IID] # type: ignore[no-any-return]

    # 烹饪剩余时间
    def property_duration15(self) -> PropertyDuration15:
        return self.properties[PropertyDuration15.IID] # type: ignore[no-any-return]


    # 停止工作
    def action_stop_cooking(self) -> ActionStopCooking:
        return self.actions[ActionStopCooking.IID] # type: ignore[no-any-return]

    # 暂停烹饪
    def action_pause_cooking(self) -> ActionPauseCooking:
        return self.actions[ActionPauseCooking.IID] # type: ignore[no-any-return]

    # 继续烹饪
    def action_resume_cooking(self) -> ActionResumeCooking:
        return self.actions[ActionResumeCooking.IID] # type: ignore[no-any-return]


