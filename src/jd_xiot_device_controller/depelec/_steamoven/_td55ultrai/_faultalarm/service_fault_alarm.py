from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_short_water import PropertyShortWater
from .properties.property_water_tank_in_place import PropertyWaterTankInPlace

# 故障报警
class ServiceFaultAlarm(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd:service:fault-alarm:0000b301:depelec:td55ultrai:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fault alarm"
        self.description["access"] = "[]"
        self.description["zh-TW"] = "故障报警"
        self.description["zh-CN"] = "故障报警"

        self.properties[PropertyShortWater.IID] = PropertyShortWater()
        self.properties[PropertyWaterTankInPlace.IID] = PropertyWaterTankInPlace()



    # 是否缺水
    def property_short_water(self) -> PropertyShortWater:
        return self.properties[PropertyShortWater.IID] # type: ignore[no-any-return]

    # 水箱是否在位
    def property_water_tank_in_place(self) -> PropertyWaterTankInPlace:
        return self.properties[PropertyWaterTankInPlace.IID] # type: ignore[no-any-return]



