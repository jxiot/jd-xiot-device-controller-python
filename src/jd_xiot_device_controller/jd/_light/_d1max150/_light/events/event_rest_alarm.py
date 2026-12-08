from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_brightness4 import PropertyBrightness4
from ..properties.property_working_duration import PropertyWorkingDuration
from ..properties.property_brightness6 import PropertyBrightness6

# 休息报警
class EventRestAlarm(EventController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:event:rest-alarm:00001a29:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Rest Alarm"
        self.description["zh-CN"] = "休息报警"

        self._observer: Callable[[int, int, int], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_brightness4 = self.__property_brightness4(o)
            property_working_duration = self.__property_working_duration(o)
            property_brightness6 = self.__property_brightness6(o)
            self._observer(property_brightness4, property_working_duration, property_brightness6)

    def observer(self, observer: Callable[[int, int, int], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_brightness4(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyBrightness4.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyBrightness4.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyBrightness4.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyBrightness4.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_working_duration(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyWorkingDuration.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyWorkingDuration.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyWorkingDuration.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyWorkingDuration.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_brightness6(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyBrightness6.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyBrightness6.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyBrightness6.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyBrightness6.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

