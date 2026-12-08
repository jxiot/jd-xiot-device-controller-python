from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_send_easylink_v2 import ActionSendEasylinkV2


from .properties.property_on_v2 import PropertyOnV2
from .properties.property_brightness_v2 import PropertyBrightnessV2
from .properties.property_color_temperature_v2 import PropertyColorTemperatureV2
from .properties.property_mode_v2 import PropertyModeV2

# 灯控面板
class ServiceLightPanel141V2(ServiceController):
    IID: int = 141
    TYPE: str = "urn:jd-spec:service:light-panel:00000001:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light Panel"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "灯控面板"

        self.properties[PropertyOnV2.IID] = PropertyOnV2()
        self.properties[PropertyBrightnessV2.IID] = PropertyBrightnessV2()
        self.properties[PropertyColorTemperatureV2.IID] = PropertyColorTemperatureV2()
        self.properties[PropertyModeV2.IID] = PropertyModeV2()

        self.actions[ActionSendEasylinkV2.IID] = ActionSendEasylinkV2()


    # 开关
    def property_on_v2(self) -> PropertyOnV2:
        return self.properties[PropertyOnV2.IID] # type: ignore[no-any-return]

    # 亮度
    def property_brightness_v2(self) -> PropertyBrightnessV2:
        return self.properties[PropertyBrightnessV2.IID] # type: ignore[no-any-return]

    # 色温
    def property_color_temperature_v2(self) -> PropertyColorTemperatureV2:
        return self.properties[PropertyColorTemperatureV2.IID] # type: ignore[no-any-return]

    # 模式
    def property_mode_v2(self) -> PropertyModeV2:
        return self.properties[PropertyModeV2.IID] # type: ignore[no-any-return]


    # 发出爽连指令
    def action_send_easylink_v2(self) -> ActionSendEasylinkV2:
        return self.actions[ActionSendEasylinkV2.IID] # type: ignore[no-any-return]


