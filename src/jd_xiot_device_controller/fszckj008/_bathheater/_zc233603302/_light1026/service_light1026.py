from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn

# 灯
class ServiceLight1026(ServiceController):
    IID: int = 1026
    TYPE: str = "urn:jd-spec:service:light:00000101:fszckj008:zc2336033-02:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn.IID] = PropertyOn()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]



