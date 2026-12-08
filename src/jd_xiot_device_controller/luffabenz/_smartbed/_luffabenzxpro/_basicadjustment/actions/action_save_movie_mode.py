from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_mode10 import PropertyMode10


import logging

_LOGGER = logging.getLogger(__name__)

# 保存模式
class ActionSaveMovieMode(ActionController):
    IID: int = 8
    TYPE: str = "urn:jd-spec:action:save-movie-mode:00002809:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Save Mode"
        self.description["zh-CN"] = "保存模式"


    # 执行 Action 调用
    async def invoke(self, property_mode10: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_mode10 is None:
            raise ValueError("参数property_mode10不能为空")
        arguments[PropertyMode10.IID] = ArgumentOperation(piid = PropertyMode10.IID, value = property_mode10)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
