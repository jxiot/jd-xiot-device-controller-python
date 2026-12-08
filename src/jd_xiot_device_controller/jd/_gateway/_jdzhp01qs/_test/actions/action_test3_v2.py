from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_color4_v2 import PropertyColor4V2
from ..properties.property_color4_v2 import PropertyColor4V2Value


import logging

_LOGGER = logging.getLogger(__name__)

# 测试方法3（组合属性）
class ActionTest3V2(ActionController):
    IID: int = 3
    TYPE: str = "urn:jd-spec:action:test:00000001:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Test 3"
        self.description["zh-CN"] = "测试方法3（组合属性）"


    # 执行 Action 调用
    async def invoke(self, property_color4: Optional[PropertyColor4V2Value]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_color4 is None:
            raise ValueError("参数property_color4不能为空")
        arguments[PropertyColor4V2.IID] = ArgumentOperation(piid = PropertyColor4V2.IID, value = property_color4.to_map())

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
