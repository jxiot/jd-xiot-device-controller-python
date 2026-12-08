from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_availability_v2 import PropertyAvailabilityV2
from .properties.property_on_v2 import PropertyOnV2

# 中继
class ServiceRepeaterV2(ServiceController):
    IID: int = 145
    TYPE: str = "urn:jd-spec:service:repeater:000000d2:jd:jdzhp01qs:2"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Repeater"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "中继"

        self.properties[PropertyAvailabilityV2.IID] = PropertyAvailabilityV2()
        self.properties[PropertyOnV2.IID] = PropertyOnV2()



    # 设备是否支持中继功能
    def property_availability_v2(self) -> PropertyAvailabilityV2:
        return self.properties[PropertyAvailabilityV2.IID] # type: ignore[no-any-return]

    # 打开
    def property_on_v2(self) -> PropertyOnV2:
        return self.properties[PropertyOnV2.IID] # type: ignore[no-any-return]



