from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn

# 灯
class ServiceLight(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:light:000007df:vatti:cxw-200-j6058:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn.IID] = PropertyOn()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]



