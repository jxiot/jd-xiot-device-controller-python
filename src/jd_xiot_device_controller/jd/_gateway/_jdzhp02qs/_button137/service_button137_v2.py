from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_click_v2 import ActionClickV2
from .actions.action_send_easylink_v2 import ActionSendEasylinkV2

from .events.event_clicked_v2 import EventClickedV2

from .properties.property_name_v2 import PropertyNameV2

# 按键 10
class ServiceButton137V2(ServiceController):
    IID: int = 137
    TYPE: str = "urn:jd-spec:service:button:00000001:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Button 10"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "按键 10"

        self.properties[PropertyNameV2.IID] = PropertyNameV2()

        self.actions[ActionClickV2.IID] = ActionClickV2()
        self.actions[ActionSendEasylinkV2.IID] = ActionSendEasylinkV2()

        self.events[EventClickedV2.IID] = EventClickedV2()

    # 名称
    def property_name_v2(self) -> PropertyNameV2:
        return self.properties[PropertyNameV2.IID] # type: ignore[no-any-return]


    # 点击
    def action_click_v2(self) -> ActionClickV2:
        return self.actions[ActionClickV2.IID] # type: ignore[no-any-return]

    # 发出爽连指令
    def action_send_easylink_v2(self) -> ActionSendEasylinkV2:
        return self.actions[ActionSendEasylinkV2.IID] # type: ignore[no-any-return]


    # 已被点击
    def event_clicked_v2(self) -> EventClickedV2:
        return self.events[EventClickedV2.IID] # type: ignore[no-any-return]

