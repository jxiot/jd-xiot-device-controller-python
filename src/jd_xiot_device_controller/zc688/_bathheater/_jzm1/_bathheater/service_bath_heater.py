from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on1 import PropertyOn1
from .properties.property_on3 import PropertyOn3
from .properties.property_on4 import PropertyOn4
from .properties.property_on5 import PropertyOn5
from .properties.property_on9 import PropertyOn9
from .properties.property_heating_target_temperature import PropertyHeatingTargetTemperature
from .properties.property_heating_duration import PropertyHeatingDuration
from .properties.property_on12 import PropertyOn12
from .properties.property_duration13 import PropertyDuration13
from .properties.property_night_light_human_sensor_switch14 import PropertyNightLightHumanSensorSwitch14
from .properties.property_duration15 import PropertyDuration15
from .properties.property_duration16 import PropertyDuration16
from .properties.property_24_start_time17 import Property24StartTime17
from .properties.property_24_end_time18 import Property24EndTime18
from .properties.property_night_light_human_sensor_switch19 import PropertyNightLightHumanSensorSwitch19
from .properties.property_duration20 import PropertyDuration20
from .properties.property_duration21 import PropertyDuration21
from .properties.property_24_start_time22 import Property24StartTime22
from .properties.property_24_end_time23 import Property24EndTime23
from .properties.property_on24 import PropertyOn24

# 浴霸
class ServiceBathHeater(ServiceController):
    IID: int = 1025
    TYPE: str = "urn:jd-spec:service:bath-heater:0001abcd:zc688:jz-m1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Bath Heater"
        self.description["zh-CN"] = "浴霸"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyOn3.IID] = PropertyOn3()
        self.properties[PropertyOn4.IID] = PropertyOn4()
        self.properties[PropertyOn5.IID] = PropertyOn5()
        self.properties[PropertyOn9.IID] = PropertyOn9()
        self.properties[PropertyHeatingTargetTemperature.IID] = PropertyHeatingTargetTemperature()
        self.properties[PropertyHeatingDuration.IID] = PropertyHeatingDuration()
        self.properties[PropertyOn12.IID] = PropertyOn12()
        self.properties[PropertyDuration13.IID] = PropertyDuration13()
        self.properties[PropertyNightLightHumanSensorSwitch14.IID] = PropertyNightLightHumanSensorSwitch14()
        self.properties[PropertyDuration15.IID] = PropertyDuration15()
        self.properties[PropertyDuration16.IID] = PropertyDuration16()
        self.properties[Property24StartTime17.IID] = Property24StartTime17()
        self.properties[Property24EndTime18.IID] = Property24EndTime18()
        self.properties[PropertyNightLightHumanSensorSwitch19.IID] = PropertyNightLightHumanSensorSwitch19()
        self.properties[PropertyDuration20.IID] = PropertyDuration20()
        self.properties[PropertyDuration21.IID] = PropertyDuration21()
        self.properties[Property24StartTime22.IID] = Property24StartTime22()
        self.properties[Property24EndTime23.IID] = Property24EndTime23()
        self.properties[PropertyOn24.IID] = PropertyOn24()



    # 待机
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 吹风
    def property_on3(self) -> PropertyOn3:
        return self.properties[PropertyOn3.IID] # type: ignore[no-any-return]

    # 换气
    def property_on4(self) -> PropertyOn4:
        return self.properties[PropertyOn4.IID] # type: ignore[no-any-return]

    # 干燥
    def property_on5(self) -> PropertyOn5:
        return self.properties[PropertyOn5.IID] # type: ignore[no-any-return]

    # AI取暖
    def property_on9(self) -> PropertyOn9:
        return self.properties[PropertyOn9.IID] # type: ignore[no-any-return]

    # 取暖目标温度
    def property_heating_target_temperature(self) -> PropertyHeatingTargetTemperature:
        return self.properties[PropertyHeatingTargetTemperature.IID] # type: ignore[no-any-return]

    # 取暖时长
    def property_heating_duration(self) -> PropertyHeatingDuration:
        return self.properties[PropertyHeatingDuration.IID] # type: ignore[no-any-return]

    # 摆叶
    def property_on12(self) -> PropertyOn12:
        return self.properties[PropertyOn12.IID] # type: ignore[no-any-return]

    # 换气时长
    def property_duration13(self) -> PropertyDuration13:
        return self.properties[PropertyDuration13.IID] # type: ignore[no-any-return]

    # 换气人感开关
    def property_night_light_human_sensor_switch14(self) -> PropertyNightLightHumanSensorSwitch14:
        return self.properties[PropertyNightLightHumanSensorSwitch14.IID] # type: ignore[no-any-return]

    # 换气人感人离时长
    def property_duration15(self) -> PropertyDuration15:
        return self.properties[PropertyDuration15.IID] # type: ignore[no-any-return]

    # 换气人感人在时长
    def property_duration16(self) -> PropertyDuration16:
        return self.properties[PropertyDuration16.IID] # type: ignore[no-any-return]

    # 换气人感开始时间
    def property_24_start_time17(self) -> Property24StartTime17:
        return self.properties[Property24StartTime17.IID] # type: ignore[no-any-return]

    # 换气人感结束时间
    def property_24_end_time18(self) -> Property24EndTime18:
        return self.properties[Property24EndTime18.IID] # type: ignore[no-any-return]

    # 人感净化风开关
    def property_night_light_human_sensor_switch19(self) -> PropertyNightLightHumanSensorSwitch19:
        return self.properties[PropertyNightLightHumanSensorSwitch19.IID] # type: ignore[no-any-return]

    # 人感净化风人离时长
    def property_duration20(self) -> PropertyDuration20:
        return self.properties[PropertyDuration20.IID] # type: ignore[no-any-return]

    # 人感净化风人在时长
    def property_duration21(self) -> PropertyDuration21:
        return self.properties[PropertyDuration21.IID] # type: ignore[no-any-return]

    # 人感净化风开始时间
    def property_24_start_time22(self) -> Property24StartTime22:
        return self.properties[Property24StartTime22.IID] # type: ignore[no-any-return]

    # 人感净化风结束时间
    def property_24_end_time23(self) -> Property24EndTime23:
        return self.properties[Property24EndTime23.IID] # type: ignore[no-any-return]

    # 假日开关
    def property_on24(self) -> PropertyOn24:
        return self.properties[PropertyOn24.IID] # type: ignore[no-any-return]



