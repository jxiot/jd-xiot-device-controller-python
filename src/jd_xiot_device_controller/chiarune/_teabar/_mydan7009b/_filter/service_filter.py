from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_reset import ActionReset

from .events.event_filter_life_exhausted import EventFilterLifeExhausted

from .properties.property_filter_life import PropertyFilterLife

# 矿化芯
class ServiceFilter(ServiceController):
    IID: int = 1005
    TYPE: str = "urn:jd-spec:service:filter:0000781b:chiarune:my-dan7009b:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Filter"
        self.description["zh-CN"] = "矿化芯"

        self.properties[PropertyFilterLife.IID] = PropertyFilterLife()

        self.actions[ActionReset.IID] = ActionReset()

        self.events[EventFilterLifeExhausted.IID] = EventFilterLifeExhausted()

    # 矿化芯寿命
    def property_filter_life(self) -> PropertyFilterLife:
        return self.properties[PropertyFilterLife.IID] # type: ignore[no-any-return]


    # 重置滤芯寿命
    def action_reset(self) -> ActionReset:
        return self.actions[ActionReset.IID] # type: ignore[no-any-return]


    # 矿化芯寿命耗尽
    def event_filter_life_exhausted(self) -> EventFilterLifeExhausted:
        return self.events[EventFilterLifeExhausted.IID] # type: ignore[no-any-return]

