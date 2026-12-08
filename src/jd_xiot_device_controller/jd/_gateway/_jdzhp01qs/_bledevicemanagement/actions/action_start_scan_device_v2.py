from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_time_out_v2 import PropertyTimeOutV2


import logging

_LOGGER = logging.getLogger(__name__)

# 开启扫描设备
class ActionStartScanDeviceV2(ActionController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:action:start-scan-device:00000d4a:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "start-scan-device"
        self.description["zh-CN"] = "开启扫描设备"


    # 执行 Action 调用
    async def invoke(self, property_time_out: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_time_out is None:
            raise ValueError("参数property_time_out不能为空")
        arguments[PropertyTimeOutV2.IID] = ArgumentOperation(piid = PropertyTimeOutV2.IID, value = property_time_out)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
