from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_group_addr import PropertyGroupAddr
from ..properties.property_code import PropertyCode

# 设备加入了组
class EventDeviceJoinedGroup(EventController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:event:device-joined-group:0000089a:jd:jdznxtd01sy:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Device Joined Group"
        self.description["zh-CN"] = "设备加入了组"

        self._observer: Callable[[int, int], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_group_addr = self.__property_group_addr(o)
            property_code = self.__property_code(o)
            self._observer(property_group_addr, property_code)

    def observer(self, observer: Callable[[int, int], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_group_addr(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyGroupAddr.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyGroupAddr.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyGroupAddr.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyGroupAddr.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_code(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyCode.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyCode.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyCode.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyCode.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

