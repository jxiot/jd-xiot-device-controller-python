from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_light_brightness import PropertyLightBrightness
from .properties.property_night_light_human_sensor_switch import PropertyNightLightHumanSensorSwitch
from .properties.property_duration11 import PropertyDuration11
from .properties.property_duration12 import PropertyDuration12
from .properties.property_start_time import PropertyStartTime
from .properties.property_end_time import PropertyEndTime

# 灯
class ServiceLight(ServiceController):
    IID: int = 1026
    TYPE: str = "urn:jd-spec:service:light:00000101:zc688:jz-ai1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyLightBrightness.IID] = PropertyLightBrightness()
        self.properties[PropertyNightLightHumanSensorSwitch.IID] = PropertyNightLightHumanSensorSwitch()
        self.properties[PropertyDuration11.IID] = PropertyDuration11()
        self.properties[PropertyDuration12.IID] = PropertyDuration12()
        self.properties[PropertyStartTime.IID] = PropertyStartTime()
        self.properties[PropertyEndTime.IID] = PropertyEndTime()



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
    def property_duration11(self) -> PropertyDuration11:
        return self.properties[PropertyDuration11.IID] # type: ignore[no-any-return]

    # 人感人在时长
    def property_duration12(self) -> PropertyDuration12:
        return self.properties[PropertyDuration12.IID] # type: ignore[no-any-return]

    # 人感开始时间
    def property_start_time(self) -> PropertyStartTime:
        return self.properties[PropertyStartTime.IID] # type: ignore[no-any-return]

    # 人感结束时间
    def property_end_time(self) -> PropertyEndTime:
        return self.properties[PropertyEndTime.IID] # type: ignore[no-any-return]



