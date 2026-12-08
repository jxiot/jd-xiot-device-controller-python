from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_group_did_v2 import PropertyGroupDidV2

from ..properties.property_group_did_v2 import PropertyGroupDidV2

import logging

_LOGGER = logging.getLogger(__name__)

# 删除组
class ActionDeleteGroupsV2(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:delete-groups:00000b59:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Delete Groups"
        self.description["zh-CN"] = "删除组"

    # Action 出参
    class Result:
        # 组did列表
        property_group_dids: list[str]

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _1: Optional[ArgumentOperation] = result[PropertyGroupDidV2.IID]
            if _1 is not None:
                self.property_group_dids = [str(item) for item in _1.values]
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyGroupDidV2)

            return

    # 执行 Action 调用
    async def invoke(self, property_group_dids: Optional[list[str]]) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        if property_group_dids is None or len(property_group_dids) == 0:
            raise ValueError("参数property_group_dids不能为空")
        arguments[PropertyGroupDidV2.IID] = ArgumentOperation(piid = PropertyGroupDidV2.IID, values = property_group_dids)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionDeleteGroupsV2.Result(out)
