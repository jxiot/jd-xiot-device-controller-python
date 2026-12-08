from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_toggle import ActionToggle


from .properties.property_on import PropertyOn
from .properties.property_brightness import PropertyBrightness
from .properties.property_color_temperature import PropertyColorTemperature
from .properties.property_name import PropertyName

# 灯
class ServiceLight(ServiceController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:service:light:000007df:jd:jdznxtd03sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyBrightness.IID] = PropertyBrightness()
        self.properties[PropertyColorTemperature.IID] = PropertyColorTemperature()
        self.properties[PropertyName.IID] = PropertyName()

        self.actions[ActionToggle.IID] = ActionToggle()


    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 亮度
    def property_brightness(self) -> PropertyBrightness:
        return self.properties[PropertyBrightness.IID] # type: ignore[no-any-return]

    # 色温
    def property_color_temperature(self) -> PropertyColorTemperature:
        return self.properties[PropertyColorTemperature.IID] # type: ignore[no-any-return]

    # 名称
    def property_name(self) -> PropertyName:
        return self.properties[PropertyName.IID] # type: ignore[no-any-return]


    # 开关切換
    def action_toggle(self) -> ActionToggle:
        return self.actions[ActionToggle.IID] # type: ignore[no-any-return]


