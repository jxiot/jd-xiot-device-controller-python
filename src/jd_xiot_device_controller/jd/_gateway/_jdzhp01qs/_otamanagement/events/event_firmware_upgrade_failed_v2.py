from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_code_v2 import PropertyCodeV2
from ..properties.property_did_v2 import PropertyDidV2

# 固件升级失败
class EventFirmwareUpgradeFailedV2(EventController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:event:firmware-upgrade-failed:00000a2a:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "firmware-upgrade-failed"
        self.description["zh-CN"] = "固件升级失败"

        self._observer: Callable[[int, str], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_code = self.__property_code(o)
            property_did = self.__property_did(o)
            self._observer(property_code, property_did)

    def observer(self, observer: Callable[[int, str], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_code(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyCodeV2.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyCodeV2.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyCodeV2.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyCodeV2.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_did(o: EventOperation) -> str :
        argument: ArgumentOperation = o.arguments[PropertyDidV2.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyDidV2.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyDidV2.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyDidV2.IID))

        value: object = objects[0]
        if not isinstance(value, str):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

