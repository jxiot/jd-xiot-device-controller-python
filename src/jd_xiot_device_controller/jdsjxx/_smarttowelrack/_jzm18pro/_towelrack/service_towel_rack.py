from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_work_mode import PropertyWorkMode
from .properties.property_target_temperature import PropertyTargetTemperature
from .properties.property_heating_duration import PropertyHeatingDuration
from .properties.property_heating_remaining_duration import PropertyHeatingRemainingDuration
from .properties.property_holiday_switch_on import PropertyHolidaySwitchOn

# 毛巾架
class ServiceTowelRack(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:towel-rack:00000001:jdsjxx:jz-m18pro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Towel Rack"
        self.description["zh-CN"] = "毛巾架"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyWorkMode.IID] = PropertyWorkMode()
        self.properties[PropertyTargetTemperature.IID] = PropertyTargetTemperature()
        self.properties[PropertyHeatingDuration.IID] = PropertyHeatingDuration()
        self.properties[PropertyHeatingRemainingDuration.IID] = PropertyHeatingRemainingDuration()
        self.properties[PropertyHolidaySwitchOn.IID] = PropertyHolidaySwitchOn()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 工作模式
    def property_work_mode(self) -> PropertyWorkMode:
        return self.properties[PropertyWorkMode.IID] # type: ignore[no-any-return]

    # 目标温度
    def property_target_temperature(self) -> PropertyTargetTemperature:
        return self.properties[PropertyTargetTemperature.IID] # type: ignore[no-any-return]

    # 加热设置时长
    def property_heating_duration(self) -> PropertyHeatingDuration:
        return self.properties[PropertyHeatingDuration.IID] # type: ignore[no-any-return]

    # 加热剩余时长
    def property_heating_remaining_duration(self) -> PropertyHeatingRemainingDuration:
        return self.properties[PropertyHeatingRemainingDuration.IID] # type: ignore[no-any-return]

    # 假日开关
    def property_holiday_switch_on(self) -> PropertyHolidaySwitchOn:
        return self.properties[PropertyHolidaySwitchOn.IID] # type: ignore[no-any-return]



