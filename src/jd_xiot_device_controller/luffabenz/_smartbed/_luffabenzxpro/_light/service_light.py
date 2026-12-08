from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_night_light import PropertyNightLight

# 夜灯
class ServiceLight(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:jd-spec:service:light:00007804:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "夜灯"

        self.properties[PropertyNightLight.IID] = PropertyNightLight()



    # 开关
    def property_night_light(self) -> PropertyNightLight:
        return self.properties[PropertyNightLight.IID] # type: ignore[no-any-return]



