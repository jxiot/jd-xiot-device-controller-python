from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController



import logging

_LOGGER = logging.getLogger(__name__)

# 行程校准
class ActionStrokeCalibration(ActionController):
    IID: int = 4
    TYPE: str = "urn:jd:action:stroke-calibration:00030400:jd:jdzncl01dy:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Stroke Calibration"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "行程校准"


    # 执行 Action 调用
    async def invoke(self, ):
        arguments: Dict[int, ArgumentOperation] = {}

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
