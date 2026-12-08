from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_fan_level import PropertyFanLevel

# 风扇
class ServiceFanControl(ServiceController):
    IID: int = 1005
    TYPE: str = "urn:jd-spec:service:fan-control:00007809:vatti:cxw-200-j6058:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fan"
        self.description["zh-CN"] = "风扇"

        self.properties[PropertyFanLevel.IID] = PropertyFanLevel()



    # 风速等级
    def property_fan_level(self) -> PropertyFanLevel:
        return self.properties[PropertyFanLevel.IID] # type: ignore[no-any-return]



