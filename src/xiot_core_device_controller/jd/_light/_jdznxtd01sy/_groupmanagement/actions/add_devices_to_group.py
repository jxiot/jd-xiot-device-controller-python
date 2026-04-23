from typing import Optional, Dict

from xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from xiot_core.spec.typedef.definition.urn.action_type import ActionType
from xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.group_addr import GroupAddr

from ..properties.code import Code

import logging

_LOGGER = logging.getLogger(__name__)

# 将设备添加到群组
class AddDevicesToGroup(ActionController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:action:add-devices-to-group:00000bb9:jd:jdznxtd01sy:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Add Devices to Group"
        self.description["zh-CN"] = "将设备添加到群组"

    # Action 出参
    class Result:
        # 回复码
        code: int

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _2: Optional[ArgumentOperation] = result[Code.IID]
            if _2 is not None:
                v = _2.values[0]
                if isinstance(v, int):
                    self.code = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", Code)

            return

    # 执行 Action 调用
    async def invoke(self, group_addr: Optional[int]) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        if group_addr is None:
            raise ValueError("参数group_addr不能为空")
        arguments[GroupAddr.IID] = ArgumentOperation(piid = GroupAddr.IID, value = group_addr)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return AddDevicesToGroup.Result(out)
