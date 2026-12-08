from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_exception import PropertyException

# 发生异常
class EventExceptionOccurred(EventController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:event:exception-occurred:00000643:jd:jdznjsq01ol:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Exception Occurred"
        self.description["zh-CN"] = "发生异常"

        self._observer: Callable[[Optional[int]], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_exception = self.__property_exception(o)
            self._observer(property_exception)

    def observer(self, observer: Callable[[Optional[int]], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_exception(o: EventOperation) -> Optional[int] :
        argument: ArgumentOperation = o.arguments[PropertyException.IID]
        if argument is None:
            return None

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyException.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyException.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

