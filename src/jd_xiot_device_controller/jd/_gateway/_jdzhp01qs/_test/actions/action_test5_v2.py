from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_settings_v2 import PropertySettingsV2
from ..properties.property_settings_v2 import PropertySettingsV2Value

from ..properties.property_settings_v2 import PropertySettingsV2
from ..properties.property_settings_v2 import PropertySettingsV2Value

import logging

_LOGGER = logging.getLogger(__name__)

# 测试方法5（嵌套组合属性）
class ActionTest5V2(ActionController):
    IID: int = 5
    TYPE: str = "urn:jd-spec:action:test:00000001:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Test 5"
        self.description["zh-CN"] = "测试方法5（嵌套组合属性）"

    # Action 出参
    class Result:
        # 设置
        property_settings: PropertySettingsV2Value

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _10: Optional[ArgumentOperation] = result[PropertySettingsV2.IID]
            if _10 is not None:
                v = _10.values[0]
                if isinstance(v, dict):
                    self.property_settings = PropertySettingsV2Value(v)
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertySettingsV2)

            return

    # 执行 Action 调用
    async def invoke(self, property_settings: Optional[PropertySettingsV2Value]) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        if property_settings is None:
            raise ValueError("参数property_settings不能为空")
        arguments[PropertySettingsV2.IID] = ArgumentOperation(piid = PropertySettingsV2.IID, value = property_settings.to_map())

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionTest5V2.Result(out)
