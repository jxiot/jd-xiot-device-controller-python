from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController


from ..properties.property_rule_info_c6_v2 import PropertyRuleInfoC6V2
from ..properties.property_rule_info_c6_v2 import PropertyRuleInfoC6V2Value

import logging

_LOGGER = logging.getLogger(__name__)

# 查询场景列表
class ActionGetRules7V2(ActionController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:action:get-rules:00000d55:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "get-rule-list"
        self.description["zh-CN"] = "查询场景列表"

    # Action 出参
    class Result:
        # 规则信息列表
        property_rule_info_c6s: list[PropertyRuleInfoC6V2Value]

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _6: Optional[ArgumentOperation] = result[PropertyRuleInfoC6V2.IID]
            if _6 is not None:
                self.property_rule_info_c6s = [PropertyRuleInfoC6V2Value(value=v) for v in _6.values if isinstance(v, dict)]
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyRuleInfoC6V2)

            return

    # 执行 Action 调用
    async def invoke(self, ) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionGetRules7V2.Result(out)
