from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_index import PropertyIndex


import logging

_LOGGER = logging.getLogger(__name__)

# 调用收藏
class ActionRecallFavorite(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:recall-favorite:00007f13:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Recall Favorite"
        self.description["zh-CN"] = "调用收藏"


    # 执行 Action 调用
    async def invoke(self, property_index: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_index is None:
            raise ValueError("参数property_index不能为空")
        arguments[PropertyIndex.IID] = ArgumentOperation(piid = PropertyIndex.IID, value = property_index)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
