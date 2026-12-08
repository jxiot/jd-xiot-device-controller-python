from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn

# 夜灯
class ServiceNightLight(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:jd-spec:service:night-light:00000004:41192832:hdz309lb-max:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Night Light"
        self.description["zh-CN"] = "夜灯"

        self.properties[PropertyOn.IID] = PropertyOn()



    # 夜灯开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]



