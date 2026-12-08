from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_time_increase import ActionTimeIncrease
from .actions.action_time_decrease import ActionTimeDecrease
from .actions.action_backrest_adjust import ActionBackrestAdjust
from .actions.action_position_adjust import ActionPositionAdjust
from .actions.action_adjust_leg import ActionAdjustLeg


from .properties.property_on1 import PropertyOn1
from .properties.property_speed import PropertySpeed
from .properties.property_zero_gravity import PropertyZeroGravity
from .properties.property_airbag_mode import PropertyAirbagMode
from .properties.property_manual_mode import PropertyManualMode
from .properties.property_massage_area import PropertyMassageArea
from .properties.property_status import PropertyStatus
from .properties.property_duration import PropertyDuration
from .properties.property_auto_program import PropertyAutoProgram
from .properties.property_direction import PropertyDirection
from .properties.property_on19 import PropertyOn19
from .properties.property_massage_intensity import PropertyMassageIntensity
from .properties.property_4d_intensity import Property4dIntensity
from .properties.property_airbag_intensity import PropertyAirbagIntensity
from .properties.property_foot_roller_intensity import PropertyFootRollerIntensity
from .properties.property_on26 import PropertyOn26

# 按摩椅主控服务
class ServiceChairControl(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:chair-control:00007c01:irest:a3250:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Massage Chair Control"
        self.description["zh-CN"] = "按摩椅主控服务"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertySpeed.IID] = PropertySpeed()
        self.properties[PropertyZeroGravity.IID] = PropertyZeroGravity()
        self.properties[PropertyAirbagMode.IID] = PropertyAirbagMode()
        self.properties[PropertyManualMode.IID] = PropertyManualMode()
        self.properties[PropertyMassageArea.IID] = PropertyMassageArea()
        self.properties[PropertyStatus.IID] = PropertyStatus()
        self.properties[PropertyDuration.IID] = PropertyDuration()
        self.properties[PropertyAutoProgram.IID] = PropertyAutoProgram()
        self.properties[PropertyDirection.IID] = PropertyDirection()
        self.properties[PropertyOn19.IID] = PropertyOn19()
        self.properties[PropertyMassageIntensity.IID] = PropertyMassageIntensity()
        self.properties[Property4dIntensity.IID] = Property4dIntensity()
        self.properties[PropertyAirbagIntensity.IID] = PropertyAirbagIntensity()
        self.properties[PropertyFootRollerIntensity.IID] = PropertyFootRollerIntensity()
        self.properties[PropertyOn26.IID] = PropertyOn26()

        self.actions[ActionTimeIncrease.IID] = ActionTimeIncrease()
        self.actions[ActionTimeDecrease.IID] = ActionTimeDecrease()
        self.actions[ActionBackrestAdjust.IID] = ActionBackrestAdjust()
        self.actions[ActionPositionAdjust.IID] = ActionPositionAdjust()
        self.actions[ActionAdjustLeg.IID] = ActionAdjustLeg()


    # 开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 按摩速度
    def property_speed(self) -> PropertySpeed:
        return self.properties[PropertySpeed.IID] # type: ignore[no-any-return]

    # 零重力
    def property_zero_gravity(self) -> PropertyZeroGravity:
        return self.properties[PropertyZeroGravity.IID] # type: ignore[no-any-return]

    # 气压模式
    def property_airbag_mode(self) -> PropertyAirbagMode:
        return self.properties[PropertyAirbagMode.IID] # type: ignore[no-any-return]

    # 手动模式
    def property_manual_mode(self) -> PropertyManualMode:
        return self.properties[PropertyManualMode.IID] # type: ignore[no-any-return]

    # 按摩部位
    def property_massage_area(self) -> PropertyMassageArea:
        return self.properties[PropertyMassageArea.IID] # type: ignore[no-any-return]

    # 运行状态
    def property_status(self) -> PropertyStatus:
        return self.properties[PropertyStatus.IID] # type: ignore[no-any-return]

    # 按摩剩余时间
    def property_duration(self) -> PropertyDuration:
        return self.properties[PropertyDuration.IID] # type: ignore[no-any-return]

    # 自动程序模式
    def property_auto_program(self) -> PropertyAutoProgram:
        return self.properties[PropertyAutoProgram.IID] # type: ignore[no-any-return]

    # 方向控制
    def property_direction(self) -> PropertyDirection:
        return self.properties[PropertyDirection.IID] # type: ignore[no-any-return]

    # 暂停开关
    def property_on19(self) -> PropertyOn19:
        return self.properties[PropertyOn19.IID] # type: ignore[no-any-return]

    # 按摩力度
    def property_massage_intensity(self) -> PropertyMassageIntensity:
        return self.properties[PropertyMassageIntensity.IID] # type: ignore[no-any-return]

    # 4D强度
    def property_4d_intensity(self) -> Property4dIntensity:
        return self.properties[Property4dIntensity.IID] # type: ignore[no-any-return]

    # 气压强度
    def property_airbag_intensity(self) -> PropertyAirbagIntensity:
        return self.properties[PropertyAirbagIntensity.IID] # type: ignore[no-any-return]

    # 滚轮揉搓强度
    def property_foot_roller_intensity(self) -> PropertyFootRollerIntensity:
        return self.properties[PropertyFootRollerIntensity.IID] # type: ignore[no-any-return]

    # 复位开关
    def property_on26(self) -> PropertyOn26:
        return self.properties[PropertyOn26.IID] # type: ignore[no-any-return]


    # 增加按摩时间
    def action_time_increase(self) -> ActionTimeIncrease:
        return self.actions[ActionTimeIncrease.IID] # type: ignore[no-any-return]

    # 减少按摩时间
    def action_time_decrease(self) -> ActionTimeDecrease:
        return self.actions[ActionTimeDecrease.IID] # type: ignore[no-any-return]

    # 靠背调整
    def action_backrest_adjust(self) -> ActionBackrestAdjust:
        return self.actions[ActionBackrestAdjust.IID] # type: ignore[no-any-return]

    # 机芯按摩位置调整
    def action_position_adjust(self) -> ActionPositionAdjust:
        return self.actions[ActionPositionAdjust.IID] # type: ignore[no-any-return]

    # 腿部调整
    def action_adjust_leg(self) -> ActionAdjustLeg:
        return self.actions[ActionAdjustLeg.IID] # type: ignore[no-any-return]


