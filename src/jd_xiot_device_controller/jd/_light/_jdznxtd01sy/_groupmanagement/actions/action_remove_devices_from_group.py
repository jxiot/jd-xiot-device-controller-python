from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_group_addr import PropertyGroupAddr

from ..properties.property_code import PropertyCode

import logging

_LOGGER = logging.getLogger(__name__)

# 从组中移除设备
class ActionRemoveDevicesFromGroup(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:remove-devices-from-group:00000bbb:jd:jdznxtd01sy:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Remove Devices from Group"
        self.description["zh-CN"] = "从组中移除设备"

    # Action 出参
    class Result:
        # 回复码
        property_code: int

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _2: Optional[ArgumentOperation] = result[PropertyCode.IID]
            if _2 is not None:
                v = _2.values[0]
                if isinstance(v, int):
                    self.property_code = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyCode)

            return

    # 执行 Action 调用
    async def invoke(self, property_group_addr: Optional[int]) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        if property_group_addr is None:
            raise ValueError("参数property_group_addr不能为空")
        arguments[PropertyGroupAddr.IID] = ArgumentOperation(piid = PropertyGroupAddr.IID, value = property_group_addr)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionRemoveDevicesFromGroup.Result(out)
