from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController


from .events.event_electricity_consumption import EventElectricityConsumption
from .events.event_water_consumption import EventWaterConsumption

from .properties.property_water_consumption import PropertyWaterConsumption
from .properties.property_on import PropertyOn
from .properties.property_working_mode import PropertyWorkingMode
from .properties.property_working_status import PropertyWorkingStatus
from .properties.property_temperature import PropertyTemperature
from .properties.property_target_temperature import PropertyTargetTemperature
from .properties.property_water_volume import PropertyWaterVolume
from .properties.property_water_freshness import PropertyWaterFreshness
from .properties.property_electricity_consumption import PropertyElectricityConsumption

# 热水器
class ServiceWaterHeater(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:water-heater:00000001:vanward:a6prox:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Water Heater Main Control"
        self.description["zh-CN"] = "热水器"

        self.properties[PropertyWaterConsumption.IID] = PropertyWaterConsumption()
        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyWorkingMode.IID] = PropertyWorkingMode()
        self.properties[PropertyWorkingStatus.IID] = PropertyWorkingStatus()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyTargetTemperature.IID] = PropertyTargetTemperature()
        self.properties[PropertyWaterVolume.IID] = PropertyWaterVolume()
        self.properties[PropertyWaterFreshness.IID] = PropertyWaterFreshness()
        self.properties[PropertyElectricityConsumption.IID] = PropertyElectricityConsumption()


        self.events[EventElectricityConsumption.IID] = EventElectricityConsumption()
        self.events[EventWaterConsumption.IID] = EventWaterConsumption()

    # 用水量
    def property_water_consumption(self) -> PropertyWaterConsumption:
        return self.properties[PropertyWaterConsumption.IID] # type: ignore[no-any-return]

    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 工作模式
    def property_working_mode(self) -> PropertyWorkingMode:
        return self.properties[PropertyWorkingMode.IID] # type: ignore[no-any-return]

    # 工作状态
    def property_working_status(self) -> PropertyWorkingStatus:
        return self.properties[PropertyWorkingStatus.IID] # type: ignore[no-any-return]

    # 当前温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 目标温度
    def property_target_temperature(self) -> PropertyTargetTemperature:
        return self.properties[PropertyTargetTemperature.IID] # type: ignore[no-any-return]

    # 热水量
    def property_water_volume(self) -> PropertyWaterVolume:
        return self.properties[PropertyWaterVolume.IID] # type: ignore[no-any-return]

    # 水质新鲜度
    def property_water_freshness(self) -> PropertyWaterFreshness:
        return self.properties[PropertyWaterFreshness.IID] # type: ignore[no-any-return]

    # 用电量
    def property_electricity_consumption(self) -> PropertyElectricityConsumption:
        return self.properties[PropertyElectricityConsumption.IID] # type: ignore[no-any-return]



    # 用电量
    def event_electricity_consumption(self) -> EventElectricityConsumption:
        return self.events[EventElectricityConsumption.IID] # type: ignore[no-any-return]

    # 用水量
    def event_water_consumption(self) -> EventWaterConsumption:
        return self.events[EventWaterConsumption.IID] # type: ignore[no-any-return]

