from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController


from ..properties.property_firmware_info_c import PropertyFirmwareInfoC
from ..properties.property_firmware_info_c import PropertyFirmwareInfoCValue
from ..properties.property_did import PropertyDid

import logging

_LOGGER = logging.getLogger(__name__)

# 获取最新固件
class ActionGetLatestFirmware(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:get-latest-firmware:00000d49:fszckj008:zc2336033-02:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "get-latest-firmware"
        self.description["zh-CN"] = "获取最新固件"

    # Action 出参
    class Result:
        # 固件信息
        property_firmware_info_c: PropertyFirmwareInfoCValue
        # 设备did
        property_did: str

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _7: Optional[ArgumentOperation] = result[PropertyFirmwareInfoC.IID]
            if _7 is not None:
                v = _7.values[0]
                if isinstance(v, dict):
                    self.property_firmware_info_c = PropertyFirmwareInfoCValue(v)
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyFirmwareInfoC)

            _11: Optional[ArgumentOperation] = result[PropertyDid.IID]
            if _11 is not None:
                v = _11.values[0]
                if isinstance(v, str):
                    self.property_did = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyDid)

            return

    # 执行 Action 调用
    async def invoke(self, ) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionGetLatestFirmware.Result(out)
