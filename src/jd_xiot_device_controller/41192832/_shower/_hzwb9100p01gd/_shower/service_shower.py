from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_current_water_temperature import PropertyCurrentWaterTemperature
from .properties.property_on6 import PropertyOn6
from .properties.property_drain_cold_water_temperature import PropertyDrainColdWaterTemperature
from .properties.property_on11 import PropertyOn11

# 淋浴花洒
class ServiceShower(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:shower:000007d6:41192832:hzwb9100-p01gd:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Shower Head"
        self.description["zh-CN"] = "淋浴花洒"

        self.properties[PropertyCurrentWaterTemperature.IID] = PropertyCurrentWaterTemperature()
        self.properties[PropertyOn6.IID] = PropertyOn6()
        self.properties[PropertyDrainColdWaterTemperature.IID] = PropertyDrainColdWaterTemperature()
        self.properties[PropertyOn11.IID] = PropertyOn11()



    # 当前水温温度
    def property_current_water_temperature(self) -> PropertyCurrentWaterTemperature:
        return self.properties[PropertyCurrentWaterTemperature.IID] # type: ignore[no-any-return]

    # 预排水开关
    def property_on6(self) -> PropertyOn6:
        return self.properties[PropertyOn6.IID] # type: ignore[no-any-return]

    # 预排温度
    def property_drain_cold_water_temperature(self) -> PropertyDrainColdWaterTemperature:
        return self.properties[PropertyDrainColdWaterTemperature.IID] # type: ignore[no-any-return]

    # 花洒状态
    def property_on11(self) -> PropertyOn11:
        return self.properties[PropertyOn11.IID] # type: ignore[no-any-return]



