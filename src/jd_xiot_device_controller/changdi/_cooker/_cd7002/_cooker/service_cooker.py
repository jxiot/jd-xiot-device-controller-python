from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_start import ActionStart
from .actions.action_stop import ActionStop
from .actions.action_pause import ActionPause
from .actions.action_resume import ActionResume
from .actions.action_recover_normal import ActionRecoverNormal


from .properties.property_mode import PropertyMode
from .properties.property_cooking_time import PropertyCookingTime
from .properties.property_remaining_time import PropertyRemainingTime
from .properties.property_adjustable5 import PropertyAdjustable5
from .properties.property_level import PropertyLevel
from .properties.property_adjustable7 import PropertyAdjustable7
from .properties.property_temperature import PropertyTemperature
from .properties.property_adjustable9 import PropertyAdjustable9
from .properties.property_status import PropertyStatus
from .properties.property_on import PropertyOn

# 厨师机
class ServiceCooker(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:cooker:0000a00b:changdi:cd7002:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Cooking Machine"
        self.description["zh-CN"] = "厨师机"

        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyCookingTime.IID] = PropertyCookingTime()
        self.properties[PropertyRemainingTime.IID] = PropertyRemainingTime()
        self.properties[PropertyAdjustable5.IID] = PropertyAdjustable5()
        self.properties[PropertyLevel.IID] = PropertyLevel()
        self.properties[PropertyAdjustable7.IID] = PropertyAdjustable7()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyAdjustable9.IID] = PropertyAdjustable9()
        self.properties[PropertyStatus.IID] = PropertyStatus()
        self.properties[PropertyOn.IID] = PropertyOn()

        self.actions[ActionStart.IID] = ActionStart()
        self.actions[ActionStop.IID] = ActionStop()
        self.actions[ActionPause.IID] = ActionPause()
        self.actions[ActionResume.IID] = ActionResume()
        self.actions[ActionRecoverNormal.IID] = ActionRecoverNormal()


    # 烹饪模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 烹饪时间
    def property_cooking_time(self) -> PropertyCookingTime:
        return self.properties[PropertyCookingTime.IID] # type: ignore[no-any-return]

    # 剩余时间
    def property_remaining_time(self) -> PropertyRemainingTime:
        return self.properties[PropertyRemainingTime.IID] # type: ignore[no-any-return]

    # 时间是否可调
    def property_adjustable5(self) -> PropertyAdjustable5:
        return self.properties[PropertyAdjustable5.IID] # type: ignore[no-any-return]

    # 烹饪档位
    def property_level(self) -> PropertyLevel:
        return self.properties[PropertyLevel.IID] # type: ignore[no-any-return]

    # 烹饪档位是否可调
    def property_adjustable7(self) -> PropertyAdjustable7:
        return self.properties[PropertyAdjustable7.IID] # type: ignore[no-any-return]

    # 烹饪温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 温度是否可调
    def property_adjustable9(self) -> PropertyAdjustable9:
        return self.properties[PropertyAdjustable9.IID] # type: ignore[no-any-return]

    # 工作状态
    def property_status(self) -> PropertyStatus:
        return self.properties[PropertyStatus.IID] # type: ignore[no-any-return]

    # 加热开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]


    # 启动
    def action_start(self) -> ActionStart:
        return self.actions[ActionStart.IID] # type: ignore[no-any-return]

    # 停止
    def action_stop(self) -> ActionStop:
        return self.actions[ActionStop.IID] # type: ignore[no-any-return]

    # 暂停
    def action_pause(self) -> ActionPause:
        return self.actions[ActionPause.IID] # type: ignore[no-any-return]

    # 继续
    def action_resume(self) -> ActionResume:
        return self.actions[ActionResume.IID] # type: ignore[no-any-return]

    # 恢复正常
    def action_recover_normal(self) -> ActionRecoverNormal:
        return self.actions[ActionRecoverNormal.IID] # type: ignore[no-any-return]


