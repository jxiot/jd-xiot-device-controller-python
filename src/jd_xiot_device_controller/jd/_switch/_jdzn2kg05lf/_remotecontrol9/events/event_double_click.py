from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController


# 双击
class EventDoubleClick(EventController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:event:double-click:000003ec:jd:jdzn2kg05lf:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Double Click"
        self.description["zh-CN"] = "双击"

        self._observer: Callable[[None], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            self._observer(None)

    def observer(self, observer: Callable[[None], None]) -> None:
        self._observer = observer

