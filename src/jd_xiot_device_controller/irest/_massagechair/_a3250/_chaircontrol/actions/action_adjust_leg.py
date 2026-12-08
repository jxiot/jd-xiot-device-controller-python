from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_direction import PropertyDirection


import logging

_LOGGER = logging.getLogger(__name__)

# 腿部调整
class ActionAdjustLeg(ActionController):
    IID: int = 7
    TYPE: str = "urn:jd:action:adjust-leg:0000a001:irest:a3250:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Adjust Leg"
        self.description["zh-CN"] = "腿部调整"


    # 执行 Action 调用
    async def invoke(self, property_direction: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_direction is None:
            raise ValueError("参数property_direction不能为空")
        arguments[PropertyDirection.IID] = ArgumentOperation(piid = PropertyDirection.IID, value = property_direction)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
