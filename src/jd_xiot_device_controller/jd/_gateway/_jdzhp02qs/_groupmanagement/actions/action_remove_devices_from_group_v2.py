from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_group_did_v2 import PropertyGroupDidV2
from ..properties.property_did_v2 import PropertyDidV2


import logging

_LOGGER = logging.getLogger(__name__)

# 从组中移除设备
class ActionRemoveDevicesFromGroupV2(ActionController):
    IID: int = 5
    TYPE: str = "urn:jd-spec:action:remove-devices-from-group:00000bbb:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Remove Devices from Group"
        self.description["zh-CN"] = "从组中移除设备"


    # 执行 Action 调用
    async def invoke(self, property_group_did: Optional[str], property_dids: Optional[list[str]]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_group_did is None:
            raise ValueError("参数property_group_did不能为空")
        arguments[PropertyGroupDidV2.IID] = ArgumentOperation(piid = PropertyGroupDidV2.IID, value = property_group_did)

        if property_dids is None or len(property_dids) == 0:
            raise ValueError("参数property_dids不能为空")
        arguments[PropertyDidV2.IID] = ArgumentOperation(piid = PropertyDidV2.IID, values = property_dids)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
