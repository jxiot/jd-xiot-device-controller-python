from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_rule_name import PropertyRuleName
from ..properties.property_delete_after_execution import PropertyDeleteAfterExecution
from ..properties.property_scene_display_config_v2 import PropertySceneDisplayConfigV2
from ..properties.property_rule_id import PropertyRuleId
from ..properties.property_rule_enable import PropertyRuleEnable
from ..properties.property_rule_content import PropertyRuleContent
from ..properties.property_content_formatter import PropertyContentFormatter
from ..properties.property_roomid import PropertyRoomid
from ..properties.property_r_description import PropertyRDescription


import logging

_LOGGER = logging.getLogger(__name__)

# 修改场景V2
class ActionEditRule9V2(ActionController):
    IID: int = 9
    TYPE: str = "urn:jd-spec:action:edit-rule:00000d51:jd:jdzhp01qs:2"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "edit-rule-v2"
        self.description["zh-CN"] = "修改场景V2"


    # 执行 Action 调用
    async def invoke(self, property_rule_name: Optional[str], property_delete_after_execution: Optional[bool], property_scene_display_config: Optional[str], property_rule_id: Optional[str], property_rule_enable: Optional[bool], property_rule_content: Optional[str], property_content_formatter: Optional[int], property_roomid: Optional[int], property_r_description: Optional[str]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_rule_name is None:
            arguments[PropertyRuleName.IID] = ArgumentOperation(PropertyRuleName.IID, value = property_rule_name)

        if property_delete_after_execution is None:
            arguments[PropertyDeleteAfterExecution.IID] = ArgumentOperation(PropertyDeleteAfterExecution.IID, value = property_delete_after_execution)

        if property_scene_display_config is None:
            arguments[PropertySceneDisplayConfigV2.IID] = ArgumentOperation(PropertySceneDisplayConfigV2.IID, value = property_scene_display_config)

        if property_rule_id is None:
            raise ValueError("参数property_rule_id不能为空")
        arguments[PropertyRuleId.IID] = ArgumentOperation(piid = PropertyRuleId.IID, value = property_rule_id)

        if property_rule_enable is None:
            raise ValueError("参数property_rule_enable不能为空")
        arguments[PropertyRuleEnable.IID] = ArgumentOperation(piid = PropertyRuleEnable.IID, value = property_rule_enable)

        if property_rule_content is None:
            raise ValueError("参数property_rule_content不能为空")
        arguments[PropertyRuleContent.IID] = ArgumentOperation(piid = PropertyRuleContent.IID, value = property_rule_content)

        if property_content_formatter is None:
            raise ValueError("参数property_content_formatter不能为空")
        arguments[PropertyContentFormatter.IID] = ArgumentOperation(piid = PropertyContentFormatter.IID, value = property_content_formatter)

        if property_roomid is None:
            arguments[PropertyRoomid.IID] = ArgumentOperation(PropertyRoomid.IID, value = property_roomid)

        if property_r_description is None:
            arguments[PropertyRDescription.IID] = ArgumentOperation(PropertyRDescription.IID, value = property_r_description)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
