from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_adjustment7 import PropertyAdjustment7


import logging

_LOGGER = logging.getLogger(__name__)

# 背部调节
class ActionBackrestAdjustment(ActionController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:action:backrest-adjustment:00002801:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Backrest Adjustment"
        self.description["zh-CN"] = "背部调节"


    # 执行 Action 调用
    async def invoke(self, property_adjustment7: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_adjustment7 is None:
            raise ValueError("参数property_adjustment7不能为空")
        arguments[PropertyAdjustment7.IID] = ArgumentOperation(piid = PropertyAdjustment7.IID, value = property_adjustment7)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
