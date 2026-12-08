from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_firmware_info_c_v2 import PropertyFirmwareInfoCV2
from ..properties.property_firmware_info_c_v2 import PropertyFirmwareInfoCV2Value
from ..properties.property_did_v2 import PropertyDidV2


import logging

_LOGGER = logging.getLogger(__name__)

# 升级固件
class ActionUpgradeFirmwareV2(ActionController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:action:upgrade-firmware:00000d49:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "upgrade-firmware"
        self.description["zh-CN"] = "升级固件"


    # 执行 Action 调用
    async def invoke(self, property_firmware_info_c: Optional[PropertyFirmwareInfoCV2Value], property_did: Optional[str]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_firmware_info_c is None:
            raise ValueError("参数property_firmware_info_c不能为空")
        arguments[PropertyFirmwareInfoCV2.IID] = ArgumentOperation(piid = PropertyFirmwareInfoCV2.IID, value = property_firmware_info_c.to_map())

        if property_did is None:
            raise ValueError("参数property_did不能为空")
        arguments[PropertyDidV2.IID] = ArgumentOperation(piid = PropertyDidV2.IID, value = property_did)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
