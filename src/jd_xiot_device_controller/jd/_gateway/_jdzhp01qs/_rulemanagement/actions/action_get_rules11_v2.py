from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController


from ..properties.property_rule_info_c19_v2 import PropertyRuleInfoC19V2
from ..properties.property_rule_info_c19_v2 import PropertyRuleInfoC19V2Value

import logging

_LOGGER = logging.getLogger(__name__)

# 查询场景列表V2
class ActionGetRules11V2(ActionController):
    IID: int = 11
    TYPE: str = "urn:jd-spec:action:get-rules:00000d55:jd:jdzhp01qs:2"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "get-rule-list-v2"
        self.description["zh-CN"] = "查询场景列表V2"

    # Action 出参
    class Result:
        # 规则信息V2列表
        property_rule_info_c19s: list[PropertyRuleInfoC19V2Value]

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _19: Optional[ArgumentOperation] = result[PropertyRuleInfoC19V2.IID]
            if _19 is not None:
                self.property_rule_info_c19s = [PropertyRuleInfoC19V2Value(value=v) for v in _19.values if isinstance(v, dict)]
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyRuleInfoC19V2)

            return

    # 执行 Action 调用
    async def invoke(self, ) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionGetRules11V2.Result(out)
