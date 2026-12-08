from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_rule_id import PropertyRuleId
from ..properties.property_timestamp import PropertyTimestamp
from ..properties.property_operation_result import PropertyOperationResult
from ..properties.property_operation_result import PropertyOperationResultValue

# 场景执行结果
class EventRuleExcutedResult(EventController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:event:rule-excuted-result:00000a3a:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "rule-excuted-result"
        self.description["zh-CN"] = "场景执行结果"

        self._observer: Callable[[str, int, list[PropertyOperationResultValue]], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_rule_id = self.__property_rule_id(o)
            property_timestamp = self.__property_timestamp(o)
            property_operation_results: list[PropertyOperationResultValue]  = self.__property_operation_results(o)
            self._observer(property_rule_id, property_timestamp, property_operation_results)

    def observer(self, observer: Callable[[str, int, list[PropertyOperationResultValue]], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_rule_id(o: EventOperation) -> str :
        argument: ArgumentOperation = o.arguments[PropertyRuleId.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyRuleId.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyRuleId.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyRuleId.IID))

        value: object = objects[0]
        if not isinstance(value, str):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_timestamp(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyTimestamp.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyTimestamp.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyTimestamp.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyTimestamp.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_operation_results(o: EventOperation) -> list[PropertyOperationResultValue]:
        argument: ArgumentOperation = o.arguments[PropertyOperationResult.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyOperationResult.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyOperationResult.IID))

        values: list[PropertyOperationResultValue] = []
        for item in objects:
            if isinstance(item, dict):
                values.append(PropertyOperationResultValue(item))
            else:
                _LOGGER.error("argument value invalid: %s", type(item).__name__)

        return values

