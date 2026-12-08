from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController


from .events.event_single_click import EventSingleClick
from .events.event_double_click import EventDoubleClick

from .properties.property_name import PropertyName

# 中键
class ServiceRemoteControl10(ServiceController):
    IID: int = 10
    TYPE: str = "urn:jd-spec:service:remote-control:000007d5:jd:jdzn3kg03lf:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Middle Button"
        self.description["zh-CN"] = "中键"

        self.properties[PropertyName.IID] = PropertyName()


        self.events[EventSingleClick.IID] = EventSingleClick()
        self.events[EventDoubleClick.IID] = EventDoubleClick()

    # 名称
    def property_name(self) -> PropertyName:
        return self.properties[PropertyName.IID] # type: ignore[no-any-return]



    # 单击
    def event_single_click(self) -> EventSingleClick:
        return self.events[EventSingleClick.IID] # type: ignore[no-any-return]

    # 双击
    def event_double_click(self) -> EventDoubleClick:
        return self.events[EventDoubleClick.IID] # type: ignore[no-any-return]

