from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_single_clean_water import PropertySingleCleanWater
from ..properties.property_single_clean_water_time import PropertySingleCleanWaterTime

# 结束用水
class EventWaterFinished(EventController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:event:water-finished:00000836:jd:jdznjsq01ol:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "water-finished"
        self.description["zh-CN"] = "结束用水"

        self._observer: Callable[[Optional[int], Optional[int]], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_single_clean_water = self.__property_single_clean_water(o)
            property_single_clean_water_time = self.__property_single_clean_water_time(o)
            self._observer(property_single_clean_water, property_single_clean_water_time)

    def observer(self, observer: Callable[[Optional[int], Optional[int]], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_single_clean_water(o: EventOperation) -> Optional[int] :
        argument: ArgumentOperation = o.arguments[PropertySingleCleanWater.IID]
        if argument is None:
            return None

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertySingleCleanWater.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertySingleCleanWater.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_single_clean_water_time(o: EventOperation) -> Optional[int] :
        argument: ArgumentOperation = o.arguments[PropertySingleCleanWaterTime.IID]
        if argument is None:
            return None

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertySingleCleanWaterTime.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertySingleCleanWaterTime.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

