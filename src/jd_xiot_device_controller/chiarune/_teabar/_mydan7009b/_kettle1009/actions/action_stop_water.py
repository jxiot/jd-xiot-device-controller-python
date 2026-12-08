from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController


from ..properties.property_status_code import PropertyStatusCode

import logging

_LOGGER = logging.getLogger(__name__)

# 左停水
class ActionStopWater(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:stop-water:00002802:chiarune:my-dan7009b:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Left Stop Water"
        self.description["zh-CN"] = "左停水"

    # Action 出参
    class Result:
        # 状态码
        property_status_code: int

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _5: Optional[ArgumentOperation] = result[PropertyStatusCode.IID]
            if _5 is not None:
                v = _5.values[0]
                if isinstance(v, int):
                    self.property_status_code = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyStatusCode)

            return

    # 执行 Action 调用
    async def invoke(self, ) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionStopWater.Result(out)
