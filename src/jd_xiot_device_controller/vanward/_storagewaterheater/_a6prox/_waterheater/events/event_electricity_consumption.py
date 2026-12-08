from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_electricity_consumption import PropertyElectricityConsumption

# 用电量
class EventElectricityConsumption(EventController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:event:electricity-consumption:2d8040af:vanward:a6prox:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "Electricity Consumption"
        self.description["zh-CN"] = "用电量"

        self._observer: Callable[[float], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_electricity_consumption = self.__property_electricity_consumption(o)
            self._observer(property_electricity_consumption)

    def observer(self, observer: Callable[[float], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_electricity_consumption(o: EventOperation) -> float :
        argument: ArgumentOperation = o.arguments[PropertyElectricityConsumption.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyElectricityConsumption.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyElectricityConsumption.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyElectricityConsumption.IID))

        value: object = objects[0]
        if not isinstance(value, float):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

