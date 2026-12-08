from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_add_rule1_v2 import ActionAddRule1V2
from .actions.action_edit_rule2_v2 import ActionEditRule2V2
from .actions.action_enable_rule_v2 import ActionEnableRuleV2
from .actions.action_trigger_rule_v2 import ActionTriggerRuleV2
from .actions.action_remove_rule_v2 import ActionRemoveRuleV2
from .actions.action_get_rules6_v2 import ActionGetRules6V2
from .actions.action_get_rules7_v2 import ActionGetRules7V2
from .actions.action_edit_rule_additional_v2 import ActionEditRuleAdditionalV2
from .actions.action_edit_rule9_v2 import ActionEditRule9V2
from .actions.action_add_rule10_v2 import ActionAddRule10V2
from .actions.action_get_rules11_v2 import ActionGetRules11V2

from .events.event_rule_removed_v2 import EventRuleRemovedV2
from .events.event_rule_added_v2 import EventRuleAddedV2
from .events.event_rule_updated_v2 import EventRuleUpdatedV2
from .events.event_rule_enabled_v2 import EventRuleEnabledV2
from .events.event_rule_started_v2 import EventRuleStartedV2
from .events.event_rule_running_v2 import EventRuleRunningV2
from .events.event_rule_excuted_result_v2 import EventRuleExcutedResultV2

from .properties.property_rule_name_v2 import PropertyRuleNameV2
from .properties.property_rule_id_v2 import PropertyRuleIdV2
from .properties.property_rule_enable_v2 import PropertyRuleEnableV2
from .properties.property_rule_content_v2 import PropertyRuleContentV2
from .properties.property_content_formatter_v2 import PropertyContentFormatterV2
from .properties.property_rule_info_c6_v2 import PropertyRuleInfoC6V2
from .properties.property_roomid_v2 import PropertyRoomidV2
from .properties.property_timestamp_v2 import PropertyTimestampV2
from .properties.property_operation_type_v2 import PropertyOperationTypeV2
from .properties.property_operation_id_v2 import PropertyOperationIdV2
from .properties.property_operation_value_v2 import PropertyOperationValueV2
from .properties.property_operation_result_v2 import PropertyOperationResultV2
from .properties.property_status_v2 import PropertyStatusV2
from .properties.property_r_description_v2 import PropertyRDescriptionV2
from .properties.property_progress_v2 import PropertyProgressV2
from .properties.property_iconid_v2 import PropertyIconidV2
from .properties.property_delete_after_execution_v2 import PropertyDeleteAfterExecutionV2
from .properties.property_scene_display_config_v2 import PropertySceneDisplayConfigV2
from .properties.property_rule_info_c19_v2 import PropertyRuleInfoC19V2

# 场景管理服务
class ServiceRuleManagementV2(ServiceController):
    IID: int = 8
    TYPE: str = "urn:jd-spec:service:rule-management:00000e78:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "rule-management"
        self.description["zh-CN"] = "场景管理服务"

        self.properties[PropertyRuleNameV2.IID] = PropertyRuleNameV2()
        self.properties[PropertyRuleIdV2.IID] = PropertyRuleIdV2()
        self.properties[PropertyRuleEnableV2.IID] = PropertyRuleEnableV2()
        self.properties[PropertyRuleContentV2.IID] = PropertyRuleContentV2()
        self.properties[PropertyContentFormatterV2.IID] = PropertyContentFormatterV2()
        self.properties[PropertyRuleInfoC6V2.IID] = PropertyRuleInfoC6V2()
        self.properties[PropertyRoomidV2.IID] = PropertyRoomidV2()
        self.properties[PropertyTimestampV2.IID] = PropertyTimestampV2()
        self.properties[PropertyOperationTypeV2.IID] = PropertyOperationTypeV2()
        self.properties[PropertyOperationIdV2.IID] = PropertyOperationIdV2()
        self.properties[PropertyOperationValueV2.IID] = PropertyOperationValueV2()
        self.properties[PropertyOperationResultV2.IID] = PropertyOperationResultV2()
        self.properties[PropertyStatusV2.IID] = PropertyStatusV2()
        self.properties[PropertyRDescriptionV2.IID] = PropertyRDescriptionV2()
        self.properties[PropertyProgressV2.IID] = PropertyProgressV2()
        self.properties[PropertyIconidV2.IID] = PropertyIconidV2()
        self.properties[PropertyDeleteAfterExecutionV2.IID] = PropertyDeleteAfterExecutionV2()
        self.properties[PropertySceneDisplayConfigV2.IID] = PropertySceneDisplayConfigV2()
        self.properties[PropertyRuleInfoC19V2.IID] = PropertyRuleInfoC19V2()

        self.actions[ActionAddRule1V2.IID] = ActionAddRule1V2()
        self.actions[ActionEditRule2V2.IID] = ActionEditRule2V2()
        self.actions[ActionEnableRuleV2.IID] = ActionEnableRuleV2()
        self.actions[ActionTriggerRuleV2.IID] = ActionTriggerRuleV2()
        self.actions[ActionRemoveRuleV2.IID] = ActionRemoveRuleV2()
        self.actions[ActionGetRules6V2.IID] = ActionGetRules6V2()
        self.actions[ActionGetRules7V2.IID] = ActionGetRules7V2()
        self.actions[ActionEditRuleAdditionalV2.IID] = ActionEditRuleAdditionalV2()
        self.actions[ActionEditRule9V2.IID] = ActionEditRule9V2()
        self.actions[ActionAddRule10V2.IID] = ActionAddRule10V2()
        self.actions[ActionGetRules11V2.IID] = ActionGetRules11V2()

        self.events[EventRuleRemovedV2.IID] = EventRuleRemovedV2()
        self.events[EventRuleAddedV2.IID] = EventRuleAddedV2()
        self.events[EventRuleUpdatedV2.IID] = EventRuleUpdatedV2()
        self.events[EventRuleEnabledV2.IID] = EventRuleEnabledV2()
        self.events[EventRuleStartedV2.IID] = EventRuleStartedV2()
        self.events[EventRuleRunningV2.IID] = EventRuleRunningV2()
        self.events[EventRuleExcutedResultV2.IID] = EventRuleExcutedResultV2()

    # 场景名称
    def property_rule_name_v2(self) -> PropertyRuleNameV2:
        return self.properties[PropertyRuleNameV2.IID] # type: ignore[no-any-return]

    # 场景id
    def property_rule_id_v2(self) -> PropertyRuleIdV2:
        return self.properties[PropertyRuleIdV2.IID] # type: ignore[no-any-return]

    # 场景使能
    def property_rule_enable_v2(self) -> PropertyRuleEnableV2:
        return self.properties[PropertyRuleEnableV2.IID] # type: ignore[no-any-return]

    # 场景内容
    def property_rule_content_v2(self) -> PropertyRuleContentV2:
        return self.properties[PropertyRuleContentV2.IID] # type: ignore[no-any-return]

    # 场景内容格式
    def property_content_formatter_v2(self) -> PropertyContentFormatterV2:
        return self.properties[PropertyContentFormatterV2.IID] # type: ignore[no-any-return]

    # 规则信息
    def property_rule_info_c6_v2(self) -> PropertyRuleInfoC6V2:
        return self.properties[PropertyRuleInfoC6V2.IID] # type: ignore[no-any-return]

    # 房间id
    def property_roomid_v2(self) -> PropertyRoomidV2:
        return self.properties[PropertyRoomidV2.IID] # type: ignore[no-any-return]

    # 时间戳
    def property_timestamp_v2(self) -> PropertyTimestampV2:
        return self.properties[PropertyTimestampV2.IID] # type: ignore[no-any-return]

    # 操作类型
    def property_operation_type_v2(self) -> PropertyOperationTypeV2:
        return self.properties[PropertyOperationTypeV2.IID] # type: ignore[no-any-return]

    # 操作id，根据operation-type决定，invoke-aciton：aid，invoke-rule：null，sleep：null,set-property:pid
    def property_operation_id_v2(self) -> PropertyOperationIdV2:
        return self.properties[PropertyOperationIdV2.IID] # type: ignore[no-any-return]

    # 操作值
    def property_operation_value_v2(self) -> PropertyOperationValueV2:
        return self.properties[PropertyOperationValueV2.IID] # type: ignore[no-any-return]

    # 操作结果
    def property_operation_result_v2(self) -> PropertyOperationResultV2:
        return self.properties[PropertyOperationResultV2.IID] # type: ignore[no-any-return]

    # 设备状态
    def property_status_v2(self) -> PropertyStatusV2:
        return self.properties[PropertyStatusV2.IID] # type: ignore[no-any-return]

    # 描述
    def property_r_description_v2(self) -> PropertyRDescriptionV2:
        return self.properties[PropertyRDescriptionV2.IID] # type: ignore[no-any-return]

    # 进度
    def property_progress_v2(self) -> PropertyProgressV2:
        return self.properties[PropertyProgressV2.IID] # type: ignore[no-any-return]

    # iconId
    def property_iconid_v2(self) -> PropertyIconidV2:
        return self.properties[PropertyIconidV2.IID] # type: ignore[no-any-return]

    # 执行完删除
    def property_delete_after_execution_v2(self) -> PropertyDeleteAfterExecutionV2:
        return self.properties[PropertyDeleteAfterExecutionV2.IID] # type: ignore[no-any-return]

    # 场景展示配置
    def property_scene_display_config_v2(self) -> PropertySceneDisplayConfigV2:
        return self.properties[PropertySceneDisplayConfigV2.IID] # type: ignore[no-any-return]

    # 规则信息V2
    def property_rule_info_c19_v2(self) -> PropertyRuleInfoC19V2:
        return self.properties[PropertyRuleInfoC19V2.IID] # type: ignore[no-any-return]


    # 添加场景
    def action_add_rule1_v2(self) -> ActionAddRule1V2:
        return self.actions[ActionAddRule1V2.IID] # type: ignore[no-any-return]

    # 修改场景
    def action_edit_rule2_v2(self) -> ActionEditRule2V2:
        return self.actions[ActionEditRule2V2.IID] # type: ignore[no-any-return]

    # 使能场景
    def action_enable_rule_v2(self) -> ActionEnableRuleV2:
        return self.actions[ActionEnableRuleV2.IID] # type: ignore[no-any-return]

    # 执行场景
    def action_trigger_rule_v2(self) -> ActionTriggerRuleV2:
        return self.actions[ActionTriggerRuleV2.IID] # type: ignore[no-any-return]

    # 删除场景
    def action_remove_rule_v2(self) -> ActionRemoveRuleV2:
        return self.actions[ActionRemoveRuleV2.IID] # type: ignore[no-any-return]

    # 查询场景
    def action_get_rules6_v2(self) -> ActionGetRules6V2:
        return self.actions[ActionGetRules6V2.IID] # type: ignore[no-any-return]

    # 查询场景列表
    def action_get_rules7_v2(self) -> ActionGetRules7V2:
        return self.actions[ActionGetRules7V2.IID] # type: ignore[no-any-return]

    # 编辑场景附加信息
    def action_edit_rule_additional_v2(self) -> ActionEditRuleAdditionalV2:
        return self.actions[ActionEditRuleAdditionalV2.IID] # type: ignore[no-any-return]

    # 修改场景V2
    def action_edit_rule9_v2(self) -> ActionEditRule9V2:
        return self.actions[ActionEditRule9V2.IID] # type: ignore[no-any-return]

    # 添加场景V2
    def action_add_rule10_v2(self) -> ActionAddRule10V2:
        return self.actions[ActionAddRule10V2.IID] # type: ignore[no-any-return]

    # 查询场景列表V2
    def action_get_rules11_v2(self) -> ActionGetRules11V2:
        return self.actions[ActionGetRules11V2.IID] # type: ignore[no-any-return]


    # 场景删除
    def event_rule_removed_v2(self) -> EventRuleRemovedV2:
        return self.events[EventRuleRemovedV2.IID] # type: ignore[no-any-return]

    # 场景创建
    def event_rule_added_v2(self) -> EventRuleAddedV2:
        return self.events[EventRuleAddedV2.IID] # type: ignore[no-any-return]

    # 场景更新
    def event_rule_updated_v2(self) -> EventRuleUpdatedV2:
        return self.events[EventRuleUpdatedV2.IID] # type: ignore[no-any-return]

    # 场景使能
    def event_rule_enabled_v2(self) -> EventRuleEnabledV2:
        return self.events[EventRuleEnabledV2.IID] # type: ignore[no-any-return]

    # 场景执行开始
    def event_rule_started_v2(self) -> EventRuleStartedV2:
        return self.events[EventRuleStartedV2.IID] # type: ignore[no-any-return]

    # 场景执行中
    def event_rule_running_v2(self) -> EventRuleRunningV2:
        return self.events[EventRuleRunningV2.IID] # type: ignore[no-any-return]

    # 场景执行结果
    def event_rule_excuted_result_v2(self) -> EventRuleExcutedResultV2:
        return self.events[EventRuleExcutedResultV2.IID] # type: ignore[no-any-return]

