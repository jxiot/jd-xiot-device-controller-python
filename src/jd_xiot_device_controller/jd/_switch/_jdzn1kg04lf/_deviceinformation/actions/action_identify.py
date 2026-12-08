from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_identify_time import PropertyIdentifyTime


import logging

_LOGGER = logging.getLogger(__name__)

# 设备定位
class ActionIdentify(ActionController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:action:identify:000007d1:jd:jdzn1kg04lf:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Identify"
        self.description["zh-CN"] = "设备定位"


    # 执行 Action 调用
    async def invoke(self, property_identify_time: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_identify_time is None:
            raise ValueError("参数property_identify_time不能为空")
        arguments[PropertyIdentifyTime.IID] = ArgumentOperation(piid = PropertyIdentifyTime.IID, value = property_identify_time)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
