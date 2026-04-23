from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.trigger_rule import TriggerRule


from .properties.mode import Mode
from .properties.duration import Duration

# 报警服务
class AlarmService(ServiceController):
    IID: int = 135
    TYPE: str = "urn:jd-spec:service:alarm-service:00000e7d:jd:jdznxtd03sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Alarm Service"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "报警服务"

        self.properties[Mode.IID] = Mode()
        self.properties[Duration.IID] = Duration()

        self.actions[TriggerRule.IID] = TriggerRule()


    # 模式
    def mode_(self) -> Mode:
        return self.properties[Mode.IID] # type: ignore[no-any-return]

    # 时长
    def duration_(self) -> Duration:
        return self.properties[Duration.IID] # type: ignore[no-any-return]


    # 执行场景
    def trigger_rule_(self) -> TriggerRule:
        return self.actions[TriggerRule.IID] # type: ignore[no-any-return]


