from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_fault_status import PropertyFaultStatus

# 故障上报
class EventFaultReport(EventController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:event:fault-report:0000000e:changdi:tc42w2j:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Fault Report"
        self.description["zh-CN"] = "故障上报"

        self._observer: Callable[[int], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_fault_status = self.__property_fault_status(o)
            self._observer(property_fault_status)

    def observer(self, observer: Callable[[int], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_fault_status(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyFaultStatus.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyFaultStatus.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyFaultStatus.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyFaultStatus.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

