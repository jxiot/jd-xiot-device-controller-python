from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn

# 氛围灯
class ServiceAmbientLight(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:ambient-light:00000003:41192832:hdz309lb-max:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Ambient Light"
        self.description["zh-CN"] = "氛围灯"

        self.properties[PropertyOn.IID] = PropertyOn()



    # 氛围灯开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]



