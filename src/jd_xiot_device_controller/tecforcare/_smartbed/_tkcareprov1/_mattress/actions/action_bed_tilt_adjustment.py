from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_adjustment8 import PropertyAdjustment8


import logging

_LOGGER = logging.getLogger(__name__)

# 床体倾斜调节
class ActionBedTiltAdjustment(ActionController):
    IID: int = 17
    TYPE: str = "urn:jd-spec:action:bed-tilt-adjustment:00002821:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Bed Tilt Adjustment"
        self.description["zh-CN"] = "床体倾斜调节"


    # 执行 Action 调用
    async def invoke(self, property_adjustment8: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_adjustment8 is None:
            raise ValueError("参数property_adjustment8不能为空")
        arguments[PropertyAdjustment8.IID] = ArgumentOperation(piid = PropertyAdjustment8.IID, value = property_adjustment8)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
