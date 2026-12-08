from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on1 import PropertyOn1
from .properties.property_brightness import PropertyBrightness
from .properties.property_color_temperature import PropertyColorTemperature
from .properties.property_on13 import PropertyOn13
from .properties.property_constant_on import PropertyConstantOn

# 灯
class ServiceLight(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:light:000007df:jdsjxx:jdo-20:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyBrightness.IID] = PropertyBrightness()
        self.properties[PropertyColorTemperature.IID] = PropertyColorTemperature()
        self.properties[PropertyOn13.IID] = PropertyOn13()
        self.properties[PropertyConstantOn.IID] = PropertyConstantOn()



    # 开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 亮度
    def property_brightness(self) -> PropertyBrightness:
        return self.properties[PropertyBrightness.IID] # type: ignore[no-any-return]

    # 色温
    def property_color_temperature(self) -> PropertyColorTemperature:
        return self.properties[PropertyColorTemperature.IID] # type: ignore[no-any-return]

    # 人体感应开关
    def property_on13(self) -> PropertyOn13:
        return self.properties[PropertyOn13.IID] # type: ignore[no-any-return]

    # 常亮
    def property_constant_on(self) -> PropertyConstantOn:
        return self.properties[PropertyConstantOn.IID] # type: ignore[no-any-return]



