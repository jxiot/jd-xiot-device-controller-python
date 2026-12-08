from typing import Optional, Callable

from jd_xiot_core.spec.typedef.definition.urn.event_type import EventType
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.operation.event_operation import EventOperation
from jd_xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.property_rule_id_v2 import PropertyRuleIdV2
from ..properties.property_timestamp_v2 import PropertyTimestampV2
from ..properties.property_operation_result_v2 import PropertyOperationResultV2
from ..properties.property_operation_result_v2 import PropertyOperationResultV2Value

# 场景执行结果
class EventRuleExcutedResultV2(EventController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:event:rule-excuted-result:00000a3a:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "rule-excuted-result"
        self.description["zh-CN"] = "场景执行结果"

        self._observer: Callable[[str, int, list[PropertyOperationResultV2Value]], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            property_rule_id = self.__property_rule_id(o)
            property_timestamp = self.__property_timestamp(o)
            property_operation_results: list[PropertyOperationResultV2Value]  = self.__property_operation_results(o)
            self._observer(property_rule_id, property_timestamp, property_operation_results)

    def observer(self, observer: Callable[[str, int, list[PropertyOperationResultV2Value]], None]) -> None:
        self._observer = observer

    @staticmethod
    def __property_rule_id(o: EventOperation) -> str :
        argument: ArgumentOperation = o.arguments[PropertyRuleIdV2.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyRuleIdV2.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyRuleIdV2.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyRuleIdV2.IID))

        value: object = objects[0]
        if not isinstance(value, str):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_timestamp(o: EventOperation) -> int :
        argument: ArgumentOperation = o.arguments[PropertyTimestampV2.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyTimestampV2.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyTimestampV2.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(PropertyTimestampV2.IID))

        value: object = objects[0]
        if not isinstance(value, int):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __property_operation_results(o: EventOperation) -> list[PropertyOperationResultV2Value]:
        argument: ArgumentOperation = o.arguments[PropertyOperationResultV2.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(PropertyOperationResultV2.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(PropertyOperationResultV2.IID))

        values: list[PropertyOperationResultV2Value] = []
        for item in objects:
            if isinstance(item, dict):
                values.append(PropertyOperationResultV2Value(item))
            else:
                _LOGGER.error("argument value invalid: %s", type(item).__name__)

        return values

