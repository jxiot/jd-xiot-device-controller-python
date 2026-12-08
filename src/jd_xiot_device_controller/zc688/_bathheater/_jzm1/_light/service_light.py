from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_light_brightness import PropertyLightBrightness
from .properties.property_night_light_human_sensor_switch import PropertyNightLightHumanSensorSwitch
from .properties.property_duration4 import PropertyDuration4
from .properties.property_duration5 import PropertyDuration5
from .properties.property_24_start_time import Property24StartTime
from .properties.property_24_end_time import Property24EndTime

# 灯
class ServiceLight(ServiceController):
    IID: int = 1026
    TYPE: str = "urn:jd-spec:service:light:00000101:zc688:jz-m1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyLightBrightness.IID] = PropertyLightBrightness()
        self.properties[PropertyNightLightHumanSensorSwitch.IID] = PropertyNightLightHumanSensorSwitch()
        self.properties[PropertyDuration4.IID] = PropertyDuration4()
        self.properties[PropertyDuration5.IID] = PropertyDuration5()
        self.properties[Property24StartTime.IID] = Property24StartTime()
        self.properties[Property24EndTime.IID] = Property24EndTime()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 亮度
    def property_light_brightness(self) -> PropertyLightBrightness:
        return self.properties[PropertyLightBrightness.IID] # type: ignore[no-any-return]

    # 人感开关
    def property_night_light_human_sensor_switch(self) -> PropertyNightLightHumanSensorSwitch:
        return self.properties[PropertyNightLightHumanSensorSwitch.IID] # type: ignore[no-any-return]

    # 人感人离时长
    def property_duration4(self) -> PropertyDuration4:
        return self.properties[PropertyDuration4.IID] # type: ignore[no-any-return]

    # 人感人在时长
    def property_duration5(self) -> PropertyDuration5:
        return self.properties[PropertyDuration5.IID] # type: ignore[no-any-return]

    # 人感开始时间
    def property_24_start_time(self) -> Property24StartTime:
        return self.properties[Property24StartTime.IID] # type: ignore[no-any-return]

    # 人感结束时间
    def property_24_end_time(self) -> Property24EndTime:
        return self.properties[Property24EndTime.IID] # type: ignore[no-any-return]



