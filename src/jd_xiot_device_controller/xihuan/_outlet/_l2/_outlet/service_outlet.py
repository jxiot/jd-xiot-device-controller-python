from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_power_on_state import PropertyPowerOnState

# 智能插座
class ServiceOutlet(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:outlet:00000001:xihuan:l2:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Smart Socket"
        self.description["zh-CN"] = "智能插座"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyPowerOnState.IID] = PropertyPowerOnState()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 上电状态
    def property_power_on_state(self) -> PropertyPowerOnState:
        return self.properties[PropertyPowerOnState.IID] # type: ignore[no-any-return]



