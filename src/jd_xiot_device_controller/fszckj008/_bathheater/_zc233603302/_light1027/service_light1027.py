from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn

# 风扇
class ServiceLight1027(ServiceController):
    IID: int = 1027
    TYPE: str = "urn:jd-spec:service:light:00000101:fszckj008:zc2336033-02:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fan"
        self.description["zh-CN"] = "风扇"

        self.properties[PropertyOn.IID] = PropertyOn()



    # 扫风
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]



