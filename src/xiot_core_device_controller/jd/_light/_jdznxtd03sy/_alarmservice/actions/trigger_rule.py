from typing import Optional, Dict

from xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from xiot_core.spec.typedef.definition.urn.action_type import ActionType
from xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.mode import Mode
from ..properties.duration import Duration


import logging

_LOGGER = logging.getLogger(__name__)

# 执行场景
class TriggerRule(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:trigger-rule:00000d53:jd:jdznxtd03sy:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "trigger-rule"
        self.description["zh-CN"] = "执行场景"


    # 执行 Action 调用
    async def invoke(self, mode: Optional[int], duration: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if mode is None:
            raise ValueError("参数mode不能为空")
        arguments[Mode.IID] = ArgumentOperation(piid = Mode.IID, value = mode)

        if duration is None:
            raise ValueError("参数duration不能为空")
        arguments[Duration.IID] = ArgumentOperation(piid = Duration.IID, value = duration)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
