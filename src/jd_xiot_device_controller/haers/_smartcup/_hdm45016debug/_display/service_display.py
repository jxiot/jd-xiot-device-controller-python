from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_display_on import PropertyDisplayOn
from .properties.property_brightness import PropertyBrightness
from .properties.property_duration import PropertyDuration

# 数显
class ServiceDisplay(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:jd-spec:service:display:00000004:haers:hdm_450_16_debug:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Display Service"
        self.description["zh-CN"] = "数显"

        self.properties[PropertyDisplayOn.IID] = PropertyDisplayOn()
        self.properties[PropertyBrightness.IID] = PropertyBrightness()
        self.properties[PropertyDuration.IID] = PropertyDuration()



    # 数显开关
    def property_display_on(self) -> PropertyDisplayOn:
        return self.properties[PropertyDisplayOn.IID] # type: ignore[no-any-return]

    # 数显亮度
    def property_brightness(self) -> PropertyBrightness:
        return self.properties[PropertyBrightness.IID] # type: ignore[no-any-return]

    # 熄屏时长
    def property_duration(self) -> PropertyDuration:
        return self.properties[PropertyDuration.IID] # type: ignore[no-any-return]



