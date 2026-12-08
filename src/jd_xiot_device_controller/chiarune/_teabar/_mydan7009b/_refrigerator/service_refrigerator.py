from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_temperature import PropertyTemperature
from .properties.property_fault import PropertyFault

# 制冷器
class ServiceRefrigerator(ServiceController):
    IID: int = 1007
    TYPE: str = "urn:jd-spec:service:refrigerator:00006ab9:chiarune:my-dan7009b:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Refrigerator"
        self.description["zh-CN"] = "制冷器"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyFault.IID] = PropertyFault()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 制冷NTC实时温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 制冷故障
    def property_fault(self) -> PropertyFault:
        return self.properties[PropertyFault.IID] # type: ignore[no-any-return]



