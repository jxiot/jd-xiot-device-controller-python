from typing import Optional, Callable

from xiot_core.spec.typedef.definition.urn.event_type import EventType
from xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from xiot_core.spec.typedef.operation.event_operation import EventOperation
from xiot_core.support.typedef.controller.event_controller import EventController

from ..properties.rule_name import RuleName
from ..properties.rule_id import RuleId
from ..properties.rule_enable import RuleEnable
from ..properties.rule_content import RuleContent

# 场景更新
class RuleUpdated(EventController):
    IID: int = 3
    TYPE: str = "urn:jd-spec:event:rule-updated:00000a36:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, EventType(string = self.TYPE))

        self.description["en-US"] = "rule-updated"
        self.description["zh-CN"] = "场景更新"

        self._observer: Callable[[str, str, bool, str], None] | None = None

    def handle_event_occurred(self, o: EventOperation) -> None:
        if self._observer is not None:
            rule_name = self.__rule_name(o)
            rule_id = self.__rule_id(o)
            rule_enable = self.__rule_enable(o)
            rule_content = self.__rule_content(o)
            self._observer(rule_name, rule_id, rule_enable, rule_content)

    def observer(self, observer: Callable[[str, str, bool, str], None]) -> None:
        self._observer = observer

    @staticmethod
    def __rule_name(o: EventOperation) -> str :
        argument: ArgumentOperation = o.arguments[RuleName.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(RuleName.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(RuleName.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(RuleName.IID))

        value: object = objects[0]
        if not isinstance(value, str):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __rule_id(o: EventOperation) -> str :
        argument: ArgumentOperation = o.arguments[RuleId.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(RuleId.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(RuleId.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(RuleId.IID))

        value: object = objects[0]
        if not isinstance(value, str):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __rule_enable(o: EventOperation) -> bool :
        argument: ArgumentOperation = o.arguments[RuleEnable.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(RuleEnable.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(RuleEnable.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(RuleEnable.IID))

        value: object = objects[0]
        if not isinstance(value, bool):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

    @staticmethod
    def __rule_content(o: EventOperation) -> str :
        argument: ArgumentOperation = o.arguments[RuleContent.IID]
        if argument is None:
            raise ValueError("argument not found: " + str(RuleContent.IID))

        objects: list[object] = argument.values
        if len(objects) == 0:
            raise ValueError("argument values is empty: " + str(RuleContent.IID))

        # max: 1
        if len(objects) > 1:
            raise ValueError("argument values.size > 1: " + str(RuleContent.IID))

        value: object = objects[0]
        if not isinstance(value, str):
            raise TypeError(f"Expected int, got {type(value).__name__}")

        return value

