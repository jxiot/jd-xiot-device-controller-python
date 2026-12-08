from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_over_temperature_fault import PropertyOverTemperatureFault
from .properties.property_dry_burning_fault import PropertyDryBurningFault
from .properties.property_sensor_fault import PropertySensorFault

# 故障信息
class ServiceFault(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:fault:00000002:deerma:awh1286:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fault Information"
        self.description["zh-CN"] = "故障信息"

        self.properties[PropertyOverTemperatureFault.IID] = PropertyOverTemperatureFault()
        self.properties[PropertyDryBurningFault.IID] = PropertyDryBurningFault()
        self.properties[PropertySensorFault.IID] = PropertySensorFault()



    # 是否超温故障
    def property_over_temperature_fault(self) -> PropertyOverTemperatureFault:
        return self.properties[PropertyOverTemperatureFault.IID] # type: ignore[no-any-return]

    # 是否干烧故障
    def property_dry_burning_fault(self) -> PropertyDryBurningFault:
        return self.properties[PropertyDryBurningFault.IID] # type: ignore[no-any-return]

    # 是否传感器故障
    def property_sensor_fault(self) -> PropertySensorFault:
        return self.properties[PropertySensorFault.IID] # type: ignore[no-any-return]



