from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_night_light import PropertyNightLight

# 床底灯
class ServiceLight(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:jd-spec:service:light:00007804:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "床底灯"

        self.properties[PropertyNightLight.IID] = PropertyNightLight()



    # 开关
    def property_night_light(self) -> PropertyNightLight:
        return self.properties[PropertyNightLight.IID] # type: ignore[no-any-return]



