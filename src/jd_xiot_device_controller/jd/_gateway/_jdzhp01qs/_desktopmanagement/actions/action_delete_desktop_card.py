from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_desk_card_number import PropertyDeskCardNumber


import logging

_LOGGER = logging.getLogger(__name__)

# 删除桌面卡片
class ActionDeleteDesktopCard(ActionController):
    IID: int = 6
    TYPE: str = "urn:jd-spec:action:delete-desktop-card:00000e30:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Delete Desktop Card"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "删除桌面卡片"


    # 执行 Action 调用
    async def invoke(self, property_desk_card_number: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_desk_card_number is None:
            raise ValueError("参数property_desk_card_number不能为空")
        arguments[PropertyDeskCardNumber.IID] = ArgumentOperation(piid = PropertyDeskCardNumber.IID, value = property_desk_card_number)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
