from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_brightness import PropertyBrightness
from .properties.property_human_sensing_light import PropertyHumanSensingLight
from .properties.property_human_sensing_duration import PropertyHumanSensingDuration

# 夜灯
class ServiceNightLight(ServiceController):
    IID: int = 1027
    TYPE: str = "urn:jd:service:night-light:0000acfd:jd:ro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Night Light"
        self.description["zh-CN"] = "夜灯"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyBrightness.IID] = PropertyBrightness()
        self.properties[PropertyHumanSensingLight.IID] = PropertyHumanSensingLight()
        self.properties[PropertyHumanSensingDuration.IID] = PropertyHumanSensingDuration()



    # 夜灯开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 夜灯亮度
    def property_brightness(self) -> PropertyBrightness:
        return self.properties[PropertyBrightness.IID] # type: ignore[no-any-return]

    # 人感夜灯
    def property_human_sensing_light(self) -> PropertyHumanSensingLight:
        return self.properties[PropertyHumanSensingLight.IID] # type: ignore[no-any-return]

    # 人感夜灯时长
    def property_human_sensing_duration(self) -> PropertyHumanSensingDuration:
        return self.properties[PropertyHumanSensingDuration.IID] # type: ignore[no-any-return]



