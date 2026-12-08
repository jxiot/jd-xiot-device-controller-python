from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_did_v2 import PropertyDidV2
from ..properties.property_pid_v2 import PropertyPidV2
from ..properties.property_name_v2 import PropertyNameV2
from ..properties.property_product_version_v2 import PropertyProductVersionV2


import logging

_LOGGER = logging.getLogger(__name__)

# 设置网关信息
class ActionSetGatewayInformationV2(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:set-gateway-information:00015133:jd:jdzhp02qs:2"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "set gateway information"
        self.description["zh-CN"] = "设置网关信息"


    # 执行 Action 调用
    async def invoke(self, property_did: Optional[str], property_pid: Optional[int], property_name: Optional[str], property_product_version: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_did is None:
            raise ValueError("参数property_did不能为空")
        arguments[PropertyDidV2.IID] = ArgumentOperation(piid = PropertyDidV2.IID, value = property_did)

        if property_pid is None:
            raise ValueError("参数property_pid不能为空")
        arguments[PropertyPidV2.IID] = ArgumentOperation(piid = PropertyPidV2.IID, value = property_pid)

        if property_name is None:
            raise ValueError("参数property_name不能为空")
        arguments[PropertyNameV2.IID] = ArgumentOperation(piid = PropertyNameV2.IID, value = property_name)

        if property_product_version is None:
            raise ValueError("参数property_product_version不能为空")
        arguments[PropertyProductVersionV2.IID] = ArgumentOperation(piid = PropertyProductVersionV2.IID, value = property_product_version)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
