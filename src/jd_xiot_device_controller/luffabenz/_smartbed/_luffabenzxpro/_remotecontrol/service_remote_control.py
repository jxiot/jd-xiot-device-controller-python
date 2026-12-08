from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_duration import PropertyDuration

# 远程控制
class ServiceRemoteControl(ServiceController):
    IID: int = 132
    TYPE: str = "urn:jd-spec:service:remote-control:00004d01:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Remote Control"
        self.description["zh-CN"] = "远程控制"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyDuration.IID] = PropertyDuration()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 持续时长
    def property_duration(self) -> PropertyDuration:
        return self.properties[PropertyDuration.IID] # type: ignore[no-any-return]



