from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_reset_filter import ActionResetFilter


from .properties.property_filter_life_level import PropertyFilterLifeLevel

# 过滤器
class ServiceFilter(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:filter:000000f1:hisense:es60-e7ai:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Filter Service"
        self.description["zh-CN"] = "过滤器"

        self.properties[PropertyFilterLifeLevel.IID] = PropertyFilterLifeLevel()

        self.actions[ActionResetFilter.IID] = ActionResetFilter()


    # 滤芯寿命
    def property_filter_life_level(self) -> PropertyFilterLifeLevel:
        return self.properties[PropertyFilterLifeLevel.IID] # type: ignore[no-any-return]


    # 重置滤芯
    def action_reset_filter(self) -> ActionResetFilter:
        return self.actions[ActionResetFilter.IID] # type: ignore[no-any-return]


