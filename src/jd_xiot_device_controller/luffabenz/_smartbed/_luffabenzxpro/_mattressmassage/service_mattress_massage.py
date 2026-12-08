from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_switch_massage_pattern import ActionSwitchMassagePattern


from .properties.property_head_massage_level import PropertyHeadMassageLevel
from .properties.property_leg_massage_level import PropertyLegMassageLevel
from .properties.property_massage_pattern import PropertyMassagePattern

# 床垫按摩服务
class ServiceMattressMassage(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:mattress-massage:00007803:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Mattress Massage"
        self.description["zh-CN"] = "床垫按摩服务"

        self.properties[PropertyHeadMassageLevel.IID] = PropertyHeadMassageLevel()
        self.properties[PropertyLegMassageLevel.IID] = PropertyLegMassageLevel()
        self.properties[PropertyMassagePattern.IID] = PropertyMassagePattern()

        self.actions[ActionSwitchMassagePattern.IID] = ActionSwitchMassagePattern()


    # 头部按摩档位
    def property_head_massage_level(self) -> PropertyHeadMassageLevel:
        return self.properties[PropertyHeadMassageLevel.IID] # type: ignore[no-any-return]

    # 腿部按摩档位
    def property_leg_massage_level(self) -> PropertyLegMassageLevel:
        return self.properties[PropertyLegMassageLevel.IID] # type: ignore[no-any-return]

    # 按摩模式
    def property_massage_pattern(self) -> PropertyMassagePattern:
        return self.properties[PropertyMassagePattern.IID] # type: ignore[no-any-return]


    # 切换按摩模式
    def action_switch_massage_pattern(self) -> ActionSwitchMassagePattern:
        return self.actions[ActionSwitchMassagePattern.IID] # type: ignore[no-any-return]


