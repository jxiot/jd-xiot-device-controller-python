from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_night_light_human_sensor_switch import PropertyNightLightHumanSensorSwitch
from .properties.property_duration3 import PropertyDuration3
from .properties.property_duration4 import PropertyDuration4
from .properties.property_24_start_time import Property24StartTime
from .properties.property_24_end_time import Property24EndTime

# 夜灯
class ServiceNightLight(ServiceController):
    IID: int = 1028
    TYPE: str = "urn:jd-spec:service:night-light:00000001:zc688:jz-m1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Night Light"
        self.description["zh-CN"] = "夜灯"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyNightLightHumanSensorSwitch.IID] = PropertyNightLightHumanSensorSwitch()
        self.properties[PropertyDuration3.IID] = PropertyDuration3()
        self.properties[PropertyDuration4.IID] = PropertyDuration4()
        self.properties[Property24StartTime.IID] = Property24StartTime()
        self.properties[Property24EndTime.IID] = Property24EndTime()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 人感开关
    def property_night_light_human_sensor_switch(self) -> PropertyNightLightHumanSensorSwitch:
        return self.properties[PropertyNightLightHumanSensorSwitch.IID] # type: ignore[no-any-return]

    # 人感人离时长
    def property_duration3(self) -> PropertyDuration3:
        return self.properties[PropertyDuration3.IID] # type: ignore[no-any-return]

    # 人感人在时长
    def property_duration4(self) -> PropertyDuration4:
        return self.properties[PropertyDuration4.IID] # type: ignore[no-any-return]

    # 人感开始时间
    def property_24_start_time(self) -> Property24StartTime:
        return self.properties[Property24StartTime.IID] # type: ignore[no-any-return]

    # 人感结束时间
    def property_24_end_time(self) -> Property24EndTime:
        return self.properties[Property24EndTime.IID] # type: ignore[no-any-return]



