from typing import Optional, Dict

from xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from xiot_core.spec.typedef.definition.urn.action_type import ActionType
from xiot_core.support.typedef.controller.action_controller import ActionController


from ..properties.firmware_info_c import FirmwareInfoC
from ..properties.firmware_info_c import FirmwareInfoCValue
from ..properties.did import Did

import logging

_LOGGER = logging.getLogger(__name__)

# 获取最新固件
class GetLatestFirmware(ActionController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:action:get-latest-firmware:00000d49:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "get-latest-firmware"
        self.description["zh-CN"] = "获取最新固件"

    # Action 出参
    class Result:
        # 固件信息
        firmware_info_c: FirmwareInfoCValue
        # 设备did
        did: str

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _7: Optional[ArgumentOperation] = result[FirmwareInfoC.IID]
            if _7 is not None:
                v = _7.values[0]
                if isinstance(v, dict):
                    self.firmware_info_c = FirmwareInfoCValue(v)
            else:
                _LOGGER.error("result error, not found: %s.IID}", FirmwareInfoC)

            _11: Optional[ArgumentOperation] = result[Did.IID]
            if _11 is not None:
                v = _11.values[0]
                if isinstance(v, str):
                    self.did = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", Did)

            return

    # 执行 Action 调用
    async def invoke(self, ) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return GetLatestFirmware.Result(out)
