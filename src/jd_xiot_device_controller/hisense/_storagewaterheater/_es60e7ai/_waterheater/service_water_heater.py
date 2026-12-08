from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_auto_sterilization_on import PropertyAutoSterilizationOn
from .properties.property_on import PropertyOn
from .properties.property_working_mode import PropertyWorkingMode
from .properties.property_working_status import PropertyWorkingStatus
from .properties.property_temperature import PropertyTemperature
from .properties.property_target_temperature import PropertyTargetTemperature
from .properties.property_water_volume import PropertyWaterVolume
from .properties.property_water_freshness import PropertyWaterFreshness
from .properties.property_appointment_time import PropertyAppointmentTime

# 热水器
class ServiceWaterHeater(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:water-heater:00000001:hisense:es60-e7ai:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Water Heater Main Control"
        self.description["zh-CN"] = "热水器"

        self.properties[PropertyAutoSterilizationOn.IID] = PropertyAutoSterilizationOn()
        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyWorkingMode.IID] = PropertyWorkingMode()
        self.properties[PropertyWorkingStatus.IID] = PropertyWorkingStatus()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyTargetTemperature.IID] = PropertyTargetTemperature()
        self.properties[PropertyWaterVolume.IID] = PropertyWaterVolume()
        self.properties[PropertyWaterFreshness.IID] = PropertyWaterFreshness()
        self.properties[PropertyAppointmentTime.IID] = PropertyAppointmentTime()



    # 自动抑菌
    def property_auto_sterilization_on(self) -> PropertyAutoSterilizationOn:
        return self.properties[PropertyAutoSterilizationOn.IID] # type: ignore[no-any-return]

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

    # 水质状态
    def property_water_freshness(self) -> PropertyWaterFreshness:
        return self.properties[PropertyWaterFreshness.IID] # type: ignore[no-any-return]

    # 加热预约时间
    def property_appointment_time(self) -> PropertyAppointmentTime:
        return self.properties[PropertyAppointmentTime.IID] # type: ignore[no-any-return]



