from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_trigger_rule import ActionTriggerRule


from .properties.property_mode import PropertyMode
from .properties.property_duration import PropertyDuration

# 报警服务
class ServiceAlarmService(ServiceController):
    IID: int = 135
    TYPE: str = "urn:jd-spec:service:alarm-service:00000e7d:jd:jdznxtd02sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Alarm Service"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "报警服务"

        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyDuration.IID] = PropertyDuration()

        self.actions[ActionTriggerRule.IID] = ActionTriggerRule()


    # 模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 时长
    def property_duration(self) -> PropertyDuration:
        return self.properties[PropertyDuration.IID] # type: ignore[no-any-return]


    # 执行场景
    def action_trigger_rule(self) -> ActionTriggerRule:
        return self.actions[ActionTriggerRule.IID] # type: ignore[no-any-return]


