from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_format import PropertyFormat

from ..properties.property_content import PropertyContent

import logging

_LOGGER = logging.getLogger(__name__)

# 播放
class ActionPlay(ActionController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:action:play:000008fa:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Play"
        self.description["zh-CN"] = "播放"

    # Action 出参
    class Result:
        # 内容
        property_content: str

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _2: Optional[ArgumentOperation] = result[PropertyContent.IID]
            if _2 is not None:
                v = _2.values[0]
                if isinstance(v, str):
                    self.property_content = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyContent)

            return

    # 执行 Action 调用
    async def invoke(self, property_format: Optional[int]) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        if property_format is None:
            raise ValueError("参数property_format不能为空")
        arguments[PropertyFormat.IID] = ArgumentOperation(piid = PropertyFormat.IID, value = property_format)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionPlay.Result(out)
