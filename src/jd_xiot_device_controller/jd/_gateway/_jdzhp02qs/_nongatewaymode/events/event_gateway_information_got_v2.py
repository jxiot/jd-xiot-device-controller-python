from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController


# 网关信息获取
class EventGatewayInformationGotV2(EventController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:event:gateway-information-got:000016f6:jd:jdzhp02qs:2"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "gateway information got"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "网关信息获取"

        self._observer: Callable[[None], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            self._observer(None)

    def observer(self, observer: Callable[[None], None]) -> None:
        self._observer = observer

