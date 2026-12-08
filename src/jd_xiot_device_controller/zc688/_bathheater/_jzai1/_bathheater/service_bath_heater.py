from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on1 import PropertyOn1
from .properties.property_on3 import PropertyOn3
from .properties.property_level4 import PropertyLevel4
from .properties.property_on5 import PropertyOn5
from .properties.property_level6 import PropertyLevel6
from .properties.property_on8 import PropertyOn8
from .properties.property_on9 import PropertyOn9
from .properties.property_on13 import PropertyOn13
from .properties.property_heating_target_temperature import PropertyHeatingTargetTemperature
from .properties.property_on16 import PropertyOn16
from .properties.property_on19 import PropertyOn19
from .properties.property_night_light_human_sensor_switch20 import PropertyNightLightHumanSensorSwitch20
from .properties.property_duration21 import PropertyDuration21
from .properties.property_duration22 import PropertyDuration22
from .properties.property_start_time23 import PropertyStartTime23
from .properties.property_end_time24 import PropertyEndTime24
from .properties.property_night_light_human_sensor_switch25 import PropertyNightLightHumanSensorSwitch25
from .properties.property_duration26 import PropertyDuration26
from .properties.property_duration27 import PropertyDuration27
from .properties.property_start_time28 import PropertyStartTime28
from .properties.property_end_time29 import PropertyEndTime29
from .properties.property_night_light_human_sensor_switch30 import PropertyNightLightHumanSensorSwitch30
from .properties.property_duration31 import PropertyDuration31
from .properties.property_duration32 import PropertyDuration32
from .properties.property_start_time33 import PropertyStartTime33
from .properties.property_end_time34 import PropertyEndTime34
from .properties.property_on35 import PropertyOn35

# 浴霸
class ServiceBathHeater(ServiceController):
    IID: int = 1025
    TYPE: str = "urn:jd-spec:service:bath-heater:0001abcd:zc688:jz-ai1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Bath Heater"
        self.description["zh-CN"] = "浴霸"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyOn3.IID] = PropertyOn3()
        self.properties[PropertyLevel4.IID] = PropertyLevel4()
        self.properties[PropertyOn5.IID] = PropertyOn5()
        self.properties[PropertyLevel6.IID] = PropertyLevel6()
        self.properties[PropertyOn8.IID] = PropertyOn8()
        self.properties[PropertyOn9.IID] = PropertyOn9()
        self.properties[PropertyOn13.IID] = PropertyOn13()
        self.properties[PropertyHeatingTargetTemperature.IID] = PropertyHeatingTargetTemperature()
        self.properties[PropertyOn16.IID] = PropertyOn16()
        self.properties[PropertyOn19.IID] = PropertyOn19()
        self.properties[PropertyNightLightHumanSensorSwitch20.IID] = PropertyNightLightHumanSensorSwitch20()
        self.properties[PropertyDuration21.IID] = PropertyDuration21()
        self.properties[PropertyDuration22.IID] = PropertyDuration22()
        self.properties[PropertyStartTime23.IID] = PropertyStartTime23()
        self.properties[PropertyEndTime24.IID] = PropertyEndTime24()
        self.properties[PropertyNightLightHumanSensorSwitch25.IID] = PropertyNightLightHumanSensorSwitch25()
        self.properties[PropertyDuration26.IID] = PropertyDuration26()
        self.properties[PropertyDuration27.IID] = PropertyDuration27()
        self.properties[PropertyStartTime28.IID] = PropertyStartTime28()
        self.properties[PropertyEndTime29.IID] = PropertyEndTime29()
        self.properties[PropertyNightLightHumanSensorSwitch30.IID] = PropertyNightLightHumanSensorSwitch30()
        self.properties[PropertyDuration31.IID] = PropertyDuration31()
        self.properties[PropertyDuration32.IID] = PropertyDuration32()
        self.properties[PropertyStartTime33.IID] = PropertyStartTime33()
        self.properties[PropertyEndTime34.IID] = PropertyEndTime34()
        self.properties[PropertyOn35.IID] = PropertyOn35()



    # 待机
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 吹风
    def property_on3(self) -> PropertyOn3:
        return self.properties[PropertyOn3.IID] # type: ignore[no-any-return]

    # 吹风档位
    def property_level4(self) -> PropertyLevel4:
        return self.properties[PropertyLevel4.IID] # type: ignore[no-any-return]

    # 换气
    def property_on5(self) -> PropertyOn5:
        return self.properties[PropertyOn5.IID] # type: ignore[no-any-return]

    # 换气档位
    def property_level6(self) -> PropertyLevel6:
        return self.properties[PropertyLevel6.IID] # type: ignore[no-any-return]

    # 干燥
    def property_on8(self) -> PropertyOn8:
        return self.properties[PropertyOn8.IID] # type: ignore[no-any-return]

    # 智能干燥
    def property_on9(self) -> PropertyOn9:
        return self.properties[PropertyOn9.IID] # type: ignore[no-any-return]

    # 取暖
    def property_on13(self) -> PropertyOn13:
        return self.properties[PropertyOn13.IID] # type: ignore[no-any-return]

    # 取暖目标温度
    def property_heating_target_temperature(self) -> PropertyHeatingTargetTemperature:
        return self.properties[PropertyHeatingTargetTemperature.IID] # type: ignore[no-any-return]

    # 摆叶
    def property_on16(self) -> PropertyOn16:
        return self.properties[PropertyOn16.IID] # type: ignore[no-any-return]

    # 异味感应
    def property_on19(self) -> PropertyOn19:
        return self.properties[PropertyOn19.IID] # type: ignore[no-any-return]

    # 换气人感开关
    def property_night_light_human_sensor_switch20(self) -> PropertyNightLightHumanSensorSwitch20:
        return self.properties[PropertyNightLightHumanSensorSwitch20.IID] # type: ignore[no-any-return]

    # 换气人感人离时长
    def property_duration21(self) -> PropertyDuration21:
        return self.properties[PropertyDuration21.IID] # type: ignore[no-any-return]

    # 换气人感人在时长
    def property_duration22(self) -> PropertyDuration22:
        return self.properties[PropertyDuration22.IID] # type: ignore[no-any-return]

    # 换气人感开始时间
    def property_start_time23(self) -> PropertyStartTime23:
        return self.properties[PropertyStartTime23.IID] # type: ignore[no-any-return]

    # 换气人感结束时间
    def property_end_time24(self) -> PropertyEndTime24:
        return self.properties[PropertyEndTime24.IID] # type: ignore[no-any-return]

    # 吹风人感开关
    def property_night_light_human_sensor_switch25(self) -> PropertyNightLightHumanSensorSwitch25:
        return self.properties[PropertyNightLightHumanSensorSwitch25.IID] # type: ignore[no-any-return]

    # 吹风人感人离时长
    def property_duration26(self) -> PropertyDuration26:
        return self.properties[PropertyDuration26.IID] # type: ignore[no-any-return]

    # 吹风人感人在时长
    def property_duration27(self) -> PropertyDuration27:
        return self.properties[PropertyDuration27.IID] # type: ignore[no-any-return]

    # 吹风人感开始时间
    def property_start_time28(self) -> PropertyStartTime28:
        return self.properties[PropertyStartTime28.IID] # type: ignore[no-any-return]

    # 吹风人感结束时间
    def property_end_time29(self) -> PropertyEndTime29:
        return self.properties[PropertyEndTime29.IID] # type: ignore[no-any-return]

    # 取暖人感开关
    def property_night_light_human_sensor_switch30(self) -> PropertyNightLightHumanSensorSwitch30:
        return self.properties[PropertyNightLightHumanSensorSwitch30.IID] # type: ignore[no-any-return]

    # 取暖人感人离时长
    def property_duration31(self) -> PropertyDuration31:
        return self.properties[PropertyDuration31.IID] # type: ignore[no-any-return]

    # 取暖人感人在时长
    def property_duration32(self) -> PropertyDuration32:
        return self.properties[PropertyDuration32.IID] # type: ignore[no-any-return]

    # 取暖人感开始时间
    def property_start_time33(self) -> PropertyStartTime33:
        return self.properties[PropertyStartTime33.IID] # type: ignore[no-any-return]

    # 取暖人感结束时间
    def property_end_time34(self) -> PropertyEndTime34:
        return self.properties[PropertyEndTime34.IID] # type: ignore[no-any-return]

    # 假日开关
    def property_on35(self) -> PropertyOn35:
        return self.properties[PropertyOn35.IID] # type: ignore[no-any-return]



