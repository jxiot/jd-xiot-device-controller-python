from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_device_info_c_v2 import PropertyDeviceInfoCV2
from ..properties.property_device_info_c_v2 import PropertyDeviceInfoCV2Value

# 设备添加
class EventDeviceAddedV2(EventController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:event:device-added:00000a2d:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "device-added"
        self.description["zh-CN"] = "设备添加"

        self._observer: Callable[[list[PropertyDeviceInfoCV2Value]], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_device_info_cs: list[PropertyDeviceInfoCV2Value]  = self.__property_device_info_cs(o)
            self._observer(property_device_info_cs)

    def observer(self, observer: Callable[[list[PropertyDeviceInfoCV2Value]], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_device_info_cs(o: EventOperation) -> list[PropertyDeviceInfoCV2Value]:
        argument: ArgumentOperation = o.arguments[PropertyDeviceInfoCV2.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyDeviceInfoCV2.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyDeviceInfoCV2.IID))

        values: list[PropertyDeviceInfoCV2Value] = []
        for item in objects:
            if isinstance(item, dict):
                values.append(PropertyDeviceInfoCV2Value(item))
            else:
                _LOGGER.error("argument value invalid: %s", type(item).__name__)

        return values

