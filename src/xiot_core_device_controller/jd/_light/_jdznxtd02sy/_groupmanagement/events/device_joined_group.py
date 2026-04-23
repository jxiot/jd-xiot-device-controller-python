from typing import Optional, Callable

from xiot_core.spec.typedef.definition.urn.event_type import EventType
from xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from xiot_core.spec.typedef.operation.event_operation import EventOperation
from xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.group_addr import GroupAddr
from ..properties.code import Code

# 设备加入了组
class DeviceJoinedGroup(EventController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:event:device-joined-group:0000089a:jd:jdznxtd02sy:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Device Joined Group"
        self.description["zh-CN"] = "设备加入了组"

        self._observer: Callable[[int, int], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            group_addr = self.__group_addr(o)
            code = self.__code(o)
            self._observer(group_addr, code)

    def observer(self, observer: Callable[[int, int], None]) -> None:
        self._observer = observer

    @staticmethod
    def __group_addr(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[GroupAddr.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(GroupAddr.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(GroupAddr.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(GroupAddr.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __code(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[Code.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(Code.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(Code.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(Code.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

