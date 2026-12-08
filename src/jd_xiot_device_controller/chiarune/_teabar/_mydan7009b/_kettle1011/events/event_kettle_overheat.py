from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_fault import PropertyFault

# 烧水壶干烧
class EventKettleOverheat(EventController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:event:kettle-overheat:00002804:jd:my-dan7009b:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Kettle Overheat"
        self.description["zh-CN"] = "烧水壶干烧"

        self._observer: Callable[[int], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_fault = self.__property_fault(o)
            self._observer(property_fault)

    def observer(self, observer: Callable[[int], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_fault(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyFault.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyFault.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyFault.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyFault.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

