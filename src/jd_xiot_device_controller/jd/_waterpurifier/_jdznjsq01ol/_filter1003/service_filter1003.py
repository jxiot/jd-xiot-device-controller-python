from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_reset_filter_life import ActionResetFilterLife

from .events.event_filter_expired import EventFilterExpired
from .events.event_filter_soon_expired import EventFilterSoonExpired

from .properties.property_filter_left_level import PropertyFilterLeftLevel
from .properties.property_name import PropertyName

# PCT滤芯
class ServiceFilter1003(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:filter:00000087:jd:jdznjsq01ol:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "filter"
        self.description["zh-CN"] = "PCT滤芯"

        self.properties[PropertyFilterLeftLevel.IID] = PropertyFilterLeftLevel()
        self.properties[PropertyName.IID] = PropertyName()

        self.actions[ActionResetFilterLife.IID] = ActionResetFilterLife()

        self.events[EventFilterExpired.IID] = EventFilterExpired()
        self.events[EventFilterSoonExpired.IID] = EventFilterSoonExpired()

    # 滤芯剩余寿命
    def property_filter_left_level(self) -> PropertyFilterLeftLevel:
        return self.properties[PropertyFilterLeftLevel.IID] # type: ignore[no-any-return]

    # 名称
    def property_name(self) -> PropertyName:
        return self.properties[PropertyName.IID] # type: ignore[no-any-return]


    # 重置滤芯
    def action_reset_filter_life(self) -> ActionResetFilterLife:
        return self.actions[ActionResetFilterLife.IID] # type: ignore[no-any-return]


    # 滤芯耗尽
    def event_filter_expired(self) -> EventFilterExpired:
        return self.events[EventFilterExpired.IID] # type: ignore[no-any-return]

    # 滤芯即将耗尽
    def event_filter_soon_expired(self) -> EventFilterSoonExpired:
        return self.events[EventFilterSoonExpired.IID] # type: ignore[no-any-return]

