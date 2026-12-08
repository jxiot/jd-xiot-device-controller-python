from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_status import PropertyStatus

# 异常报警
class ServiceFault(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:fault:00000002:hisense:es60-e7ai:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fault Information"
        self.description["zh-CN"] = "异常报警"

        self.properties[PropertyStatus.IID] = PropertyStatus()



    # 异常状态
    def property_status(self) -> PropertyStatus:
        return self.properties[PropertyStatus.IID] # type: ignore[no-any-return]



