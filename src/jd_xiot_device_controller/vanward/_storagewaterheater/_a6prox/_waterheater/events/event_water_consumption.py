from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_water_consumption import PropertyWaterConsumption

# 用水量
class EventWaterConsumption(EventController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:event:water-consumption:73fc27b9:vanward:a6prox:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Water Consumption"
        self.description["zh-CN"] = "用水量"

        self._observer: Callable[[float], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_water_consumption = self.__property_water_consumption(o)
            self._observer(property_water_consumption)

    def observer(self, observer: Callable[[float], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_water_consumption(o: EventOperation) -> float :
        argument: ArgumentOperation = o.arguments[PropertyWaterConsumption.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyWaterConsumption.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyWaterConsumption.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyWaterConsumption.IID))

        value: object = objects[0]
        if not isinstance(value, float):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

