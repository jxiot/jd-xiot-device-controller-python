from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_rule_id_v2 import PropertyRuleIdV2

from ..properties.property_rule_info_c6_v2 import PropertyRuleInfoC6V2
from ..properties.property_rule_info_c6_v2 import PropertyRuleInfoC6V2Value

import logging

_LOGGER = logging.getLogger(__name__)

# 查询场景
class ActionGetRules6V2(ActionController):
    IID: int = 6
    TYPE: str = "urn:jd-spec:action:get-rules:00000d55:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "get-rule"
        self.description["zh-CN"] = "查询场景"

    # Action 出参
    class Result:
        # 规则信息
        property_rule_info_c6: PropertyRuleInfoC6V2Value

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _6: Optional[ArgumentOperation] = result[PropertyRuleInfoC6V2.IID]
            if _6 is not None:
                v = _6.values[0]
                if isinstance(v, dict):
                    self.property_rule_info_c6 = PropertyRuleInfoC6V2Value(v)
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyRuleInfoC6V2)

            return

    # 执行 Action 调用
    async def invoke(self, property_rule_id: Optional[str]) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        if property_rule_id is None:
            raise ValueError("参数property_rule_id不能为空")
        arguments[PropertyRuleIdV2.IID] = ArgumentOperation(piid = PropertyRuleIdV2.IID, value = property_rule_id)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionGetRules6V2.Result(out)
