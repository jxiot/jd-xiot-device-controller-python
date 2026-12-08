from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_brightness import PropertyBrightness
from .properties.property_color_temperature import PropertyColorTemperature
from .properties.property_light_scene_mode import PropertyLightSceneMode

# 灯
class ServiceLight(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:light:00000001:jingheng:6888:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyBrightness.IID] = PropertyBrightness()
        self.properties[PropertyColorTemperature.IID] = PropertyColorTemperature()
        self.properties[PropertyLightSceneMode.IID] = PropertyLightSceneMode()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 亮度
    def property_brightness(self) -> PropertyBrightness:
        return self.properties[PropertyBrightness.IID] # type: ignore[no-any-return]

    # 色温
    def property_color_temperature(self) -> PropertyColorTemperature:
        return self.properties[PropertyColorTemperature.IID] # type: ignore[no-any-return]

    # 灯光模式
    def property_light_scene_mode(self) -> PropertyLightSceneMode:
        return self.properties[PropertyLightSceneMode.IID] # type: ignore[no-any-return]



