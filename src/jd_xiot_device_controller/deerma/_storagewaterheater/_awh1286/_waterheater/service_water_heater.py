from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_temperature import PropertyTemperature
from .properties.property_working_status import PropertyWorkingStatus
from .properties.property_water_volume import PropertyWaterVolume
from .properties.property_target_temperature import PropertyTargetTemperature
from .properties.property_supply_start_time import PropertySupplyStartTime
from .properties.property_supply_end_time import PropertySupplyEndTime
from .properties.property_fast_heating import PropertyFastHeating
from .properties.property_working_mode import PropertyWorkingMode
from .properties.property_water_quality import PropertyWaterQuality

# 热水器
class ServiceWaterHeater(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:water-heater:00000001:deerma:awh1286:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Water Heater Main Control"
        self.description["zh-CN"] = "热水器"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyWorkingStatus.IID] = PropertyWorkingStatus()
        self.properties[PropertyWaterVolume.IID] = PropertyWaterVolume()
        self.properties[PropertyTargetTemperature.IID] = PropertyTargetTemperature()
        self.properties[PropertySupplyStartTime.IID] = PropertySupplyStartTime()
        self.properties[PropertySupplyEndTime.IID] = PropertySupplyEndTime()
        self.properties[PropertyFastHeating.IID] = PropertyFastHeating()
        self.properties[PropertyWorkingMode.IID] = PropertyWorkingMode()
        self.properties[PropertyWaterQuality.IID] = PropertyWaterQuality()



    # 总开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 实时温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 工作状态
    def property_working_status(self) -> PropertyWorkingStatus:
        return self.properties[PropertyWorkingStatus.IID] # type: ignore[no-any-return]

    # 热水量
    def property_water_volume(self) -> PropertyWaterVolume:
        return self.properties[PropertyWaterVolume.IID] # type: ignore[no-any-return]

    # 目标温度
    def property_target_temperature(self) -> PropertyTargetTemperature:
        return self.properties[PropertyTargetTemperature.IID] # type: ignore[no-any-return]

    # 热水供应开始时间
    def property_supply_start_time(self) -> PropertySupplyStartTime:
        return self.properties[PropertySupplyStartTime.IID] # type: ignore[no-any-return]

    # 热水供应结束时间
    def property_supply_end_time(self) -> PropertySupplyEndTime:
        return self.properties[PropertySupplyEndTime.IID] # type: ignore[no-any-return]

    # 速热（功率选择）
    def property_fast_heating(self) -> PropertyFastHeating:
        return self.properties[PropertyFastHeating.IID] # type: ignore[no-any-return]

    # 工作模式
    def property_working_mode(self) -> PropertyWorkingMode:
        return self.properties[PropertyWorkingMode.IID] # type: ignore[no-any-return]

    # 水质状态
    def property_water_quality(self) -> PropertyWaterQuality:
        return self.properties[PropertyWaterQuality.IID] # type: ignore[no-any-return]



