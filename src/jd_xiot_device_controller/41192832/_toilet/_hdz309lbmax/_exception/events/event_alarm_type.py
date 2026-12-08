from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_exception_info import PropertyExceptionInfo

# 报警类型
class EventAlarmType(EventController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:event:alarm-type:00000001:41192832:hdz309lb-max:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Alarm Type"
        self.description["zh-CN"] = "报警类型"

        self._observer: Callable[[int], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_exception_info = self.__property_exception_info(o)
            self._observer(property_exception_info)

    def observer(self, observer: Callable[[int], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_exception_info(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyExceptionInfo.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyExceptionInfo.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyExceptionInfo.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyExceptionInfo.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

