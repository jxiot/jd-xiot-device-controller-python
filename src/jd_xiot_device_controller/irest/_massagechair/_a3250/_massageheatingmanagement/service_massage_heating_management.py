from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on2 import PropertyOn2
from .properties.property_on3 import PropertyOn3

# 按摩加热服务
class ServiceMassageHeatingManagement(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:jd-spec:service:massage-heating-management:00007c03:irest:a3250:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Massage Heating Management"
        self.description["zh-CN"] = "按摩加热服务"

        self.properties[PropertyOn2.IID] = PropertyOn2()
        self.properties[PropertyOn3.IID] = PropertyOn3()



    # 背部加热
    def property_on2(self) -> PropertyOn2:
        return self.properties[PropertyOn2.IID] # type: ignore[no-any-return]

    # 腿部加热
    def property_on3(self) -> PropertyOn3:
        return self.properties[PropertyOn3.IID] # type: ignore[no-any-return]



