from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController


from ..properties.property_group_addr import PropertyGroupAddr

import logging

_LOGGER = logging.getLogger(__name__)

# 获取组信息
class ActionGetGroups(ActionController):
    IID: int = 3
    TYPE: str = "urn:jd-spec:action:get-groups:00000b5a:jd:jdznxtd03sy:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Get Groups"
        self.description["zh-CN"] = "获取组信息"

    # Action 出参
    class Result:
        # 组短地址
        property_group_addr: int

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _1: Optional[ArgumentOperation] = result[PropertyGroupAddr.IID]
            if _1 is not None:
                v = _1.values[0]
                if isinstance(v, int):
                    self.property_group_addr = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyGroupAddr)

            return

    # 执行 Action 调用
    async def invoke(self, ) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionGetGroups.Result(out)
