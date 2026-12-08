from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_rule_name_v2 import PropertyRuleNameV2
from ..properties.property_delete_after_execution_v2 import PropertyDeleteAfterExecutionV2
from ..properties.property_scene_display_config_v2 import PropertySceneDisplayConfigV2
from ..properties.property_rule_enable_v2 import PropertyRuleEnableV2
from ..properties.property_rule_content_v2 import PropertyRuleContentV2
from ..properties.property_content_formatter_v2 import PropertyContentFormatterV2
from ..properties.property_roomid_v2 import PropertyRoomidV2
from ..properties.property_r_description_v2 import PropertyRDescriptionV2

from ..properties.property_rule_id_v2 import PropertyRuleIdV2

import logging

_LOGGER = logging.getLogger(__name__)

# 添加场景V2
class ActionAddRule10V2(ActionController):
    IID: int = 10
    TYPE: str = "urn:jd-spec:action:add-rule:00000d50:jd:jdzhp02qs:2"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "add-rule-v2"
        self.description["zh-CN"] = "添加场景V2"

    # Action 出参
    class Result:
        # 场景id
        property_rule_id: str

        def __init__(self, result: Dict[int, ArgumentOperation]):
            _2: Optional[ArgumentOperation] = result[PropertyRuleIdV2.IID]
            if _2 is not None:
                v = _2.values[0]
                if isinstance(v, str):
                    self.property_rule_id = v
            else:
                _LOGGER.error("result error, not found: %s.IID}", PropertyRuleIdV2)

            return

    # 执行 Action 调用
    async def invoke(self, property_rule_name: Optional[str], property_delete_after_execution: Optional[bool], property_scene_display_config: Optional[str], property_rule_enable: Optional[bool], property_rule_content: Optional[str], property_content_formatter: Optional[int], property_roomid: Optional[int], property_r_description: Optional[str]) -> Result:
        arguments: Dict[int, ArgumentOperation] = {}

        if property_rule_name is None:
            raise ValueError("参数property_rule_name不能为空")
        arguments[PropertyRuleNameV2.IID] = ArgumentOperation(piid = PropertyRuleNameV2.IID, value = property_rule_name)

        if property_delete_after_execution is None:
            arguments[PropertyDeleteAfterExecutionV2.IID] = ArgumentOperation(PropertyDeleteAfterExecutionV2.IID, value = property_delete_after_execution)

        if property_scene_display_config is None:
            arguments[PropertySceneDisplayConfigV2.IID] = ArgumentOperation(PropertySceneDisplayConfigV2.IID, value = property_scene_display_config)

        if property_rule_enable is None:
            raise ValueError("参数property_rule_enable不能为空")
        arguments[PropertyRuleEnableV2.IID] = ArgumentOperation(piid = PropertyRuleEnableV2.IID, value = property_rule_enable)

        if property_rule_content is None:
            raise ValueError("参数property_rule_content不能为空")
        arguments[PropertyRuleContentV2.IID] = ArgumentOperation(piid = PropertyRuleContentV2.IID, value = property_rule_content)

        if property_content_formatter is None:
            raise ValueError("参数property_content_formatter不能为空")
        arguments[PropertyContentFormatterV2.IID] = ArgumentOperation(piid = PropertyContentFormatterV2.IID, value = property_content_formatter)

        if property_roomid is None:
            arguments[PropertyRoomidV2.IID] = ArgumentOperation(PropertyRoomidV2.IID, value = property_roomid)

        if property_r_description is None:
            arguments[PropertyRDescriptionV2.IID] = ArgumentOperation(PropertyRDescriptionV2.IID, value = property_r_description)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        out: Dict[int, ArgumentOperation] = await invocation.call(self.iid, arguments)
        return ActionAddRule10V2.Result(out)
