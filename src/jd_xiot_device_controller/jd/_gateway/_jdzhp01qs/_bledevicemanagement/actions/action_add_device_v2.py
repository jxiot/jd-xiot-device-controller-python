from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_did_v2 import PropertyDidV2

from ..properties.property_status_code_v2 import PropertyStatusCodeV2

import logging

_LOGGER = logging.getLogger(__name__)

# 添加设备
class ActionAddDeviceV2(ActionController):
    IID: int = 4
    TYPE: str = "urn:jd-spec:action:add-device:00000d4a:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "add-device"
        self.description["zh-CN"] = "添加设备"

    # Action 出参
    class Result:
        # 状态码
        property_status_code: int

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _8: Optional[ArgumentOperation] = result[PropertyStatusCodeV2.IID]
            if _8 is not None:
                v = _8.values[0]
                if isinstance(v, int):
                    self.property_status_code = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyStatusCodeV2)

            return

    # 执行 Action 调用
    async def invoke(self, property_did: Optional[str]) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        if property_did is None:
            raise ValueError("参数property_did不能为空")
        arguments[PropertyDidV2.IID] = ArgumentOperation(piid = PropertyDidV2.IID, value = property_did)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionAddDeviceV2.Result(out)
