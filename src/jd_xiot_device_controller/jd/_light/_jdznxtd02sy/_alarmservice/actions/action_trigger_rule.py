from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_mode import PropertyMode
from ..properties.property_duration import PropertyDuration


import logging

_LOGGER = logging.getLogger(__name__)

# 执行场景
class ActionTriggerRule(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:trigger-rule:00000d53:jd:jdznxtd02sy:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "trigger-rule"
        self.description["zh-CN"] = "执行场景"


    # 执行 Action 调用
    async def invoke(self, property_mode: Optional[int], property_duration: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_mode is None:
            raise ValueError("参数property_mode不能为空")
        arguments[PropertyMode.IID] = ArgumentOperation(piid = PropertyMode.IID, value = property_mode)

        if property_duration is None:
            raise ValueError("参数property_duration不能为空")
        arguments[PropertyDuration.IID] = ArgumentOperation(piid = PropertyDuration.IID, value = property_duration)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
