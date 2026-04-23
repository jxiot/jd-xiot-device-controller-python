from typing import Optional, Callable

from xiot_core.spec.typedef.definition.urn.event_type import EventType
from xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from xiot_core.spec.typedef.operation.event_operation import EventOperation
from xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.brightness4 import Brightness4
from ..properties.working_duration import WorkingDuration
from ..properties.brightness6 import Brightness6

# 休息报警
class RestAlarm(EventController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:event:rest-alarm:00001a29:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Rest Alarm"
        self.description["zh-CN"] = "休息报警"

        self._observer: Callable[[int, int, int], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            brightness4 = self.__brightness4(o)
            working_duration = self.__working_duration(o)
            brightness6 = self.__brightness6(o)
            self._observer(brightness4, working_duration, brightness6)

    def observer(self, observer: Callable[[int, int, int], None]) -> None:
        self._observer = observer

    @staticmethod
    def __brightness4(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[Brightness4.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(Brightness4.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(Brightness4.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(Brightness4.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __working_duration(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[WorkingDuration.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(WorkingDuration.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(WorkingDuration.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(WorkingDuration.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __brightness6(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[Brightness6.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(Brightness6.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(Brightness6.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(Brightness6.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

