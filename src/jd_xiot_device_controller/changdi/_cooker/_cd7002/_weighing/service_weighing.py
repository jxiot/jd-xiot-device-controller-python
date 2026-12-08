from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_reset_weight import ActionResetWeight


from .properties.property_weight import PropertyWeight
from .properties.property_on import PropertyOn

# 称重功能
class ServiceWeighing(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:jd-spec:service:weighing:00000001:changdi:cd7002:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Weighing Function"
        self.description["zh-CN"] = "称重功能"

        self.properties[PropertyWeight.IID] = PropertyWeight()
        self.properties[PropertyOn.IID] = PropertyOn()

        self.actions[ActionResetWeight.IID] = ActionResetWeight()


    # 称重重量
    def property_weight(self) -> PropertyWeight:
        return self.properties[PropertyWeight.IID] # type: ignore[no-any-return]

    # 称重开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]


    # 称重清零
    def action_reset_weight(self) -> ActionResetWeight:
        return self.actions[ActionResetWeight.IID] # type: ignore[no-any-return]


