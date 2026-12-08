from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_reboot_system_v2 import ActionRebootSystemV2
from .actions.action_logout_v2 import ActionLogoutV2
from .actions.action_screen_off_v2 import ActionScreenOffV2
from .actions.action_screen_on_v2 import ActionScreenOnV2


from .properties.property_mute_v2 import PropertyMuteV2
from .properties.property_voice_assistant_enabled_v2 import PropertyVoiceAssistantEnabledV2
from .properties.property_brightness_v2 import PropertyBrightnessV2
from .properties.property_volume4_v2 import PropertyVolume4V2
from .properties.property_volume5_v2 import PropertyVolume5V2
from .properties.property_volume6_v2 import PropertyVolume6V2
from .properties.property_volume7_v2 import PropertyVolume7V2

# 系统设置
class ServiceSystemSetupV2(ServiceController):
    IID: int = 17
    TYPE: str = "urn:jd-spec:service:system-setup:00000e7e:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "System Setup"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "系统设置"

        self.properties[PropertyMuteV2.IID] = PropertyMuteV2()
        self.properties[PropertyVoiceAssistantEnabledV2.IID] = PropertyVoiceAssistantEnabledV2()
        self.properties[PropertyBrightnessV2.IID] = PropertyBrightnessV2()
        self.properties[PropertyVolume4V2.IID] = PropertyVolume4V2()
        self.properties[PropertyVolume5V2.IID] = PropertyVolume5V2()
        self.properties[PropertyVolume6V2.IID] = PropertyVolume6V2()
        self.properties[PropertyVolume7V2.IID] = PropertyVolume7V2()

        self.actions[ActionRebootSystemV2.IID] = ActionRebootSystemV2()
        self.actions[ActionLogoutV2.IID] = ActionLogoutV2()
        self.actions[ActionScreenOffV2.IID] = ActionScreenOffV2()
        self.actions[ActionScreenOnV2.IID] = ActionScreenOnV2()


    # 静音
    def property_mute_v2(self) -> PropertyMuteV2:
        return self.properties[PropertyMuteV2.IID] # type: ignore[no-any-return]

    # 语音助手使能
    def property_voice_assistant_enabled_v2(self) -> PropertyVoiceAssistantEnabledV2:
        return self.properties[PropertyVoiceAssistantEnabledV2.IID] # type: ignore[no-any-return]

    # 亮度
    def property_brightness_v2(self) -> PropertyBrightnessV2:
        return self.properties[PropertyBrightnessV2.IID] # type: ignore[no-any-return]

    # 媒体音量
    def property_volume4_v2(self) -> PropertyVolume4V2:
        return self.properties[PropertyVolume4V2.IID] # type: ignore[no-any-return]

    # 通话音量
    def property_volume5_v2(self) -> PropertyVolume5V2:
        return self.properties[PropertyVolume5V2.IID] # type: ignore[no-any-return]

    # 闹钟音量
    def property_volume6_v2(self) -> PropertyVolume6V2:
        return self.properties[PropertyVolume6V2.IID] # type: ignore[no-any-return]

    # 通知音量
    def property_volume7_v2(self) -> PropertyVolume7V2:
        return self.properties[PropertyVolume7V2.IID] # type: ignore[no-any-return]


    # 重启系统
    def action_reboot_system_v2(self) -> ActionRebootSystemV2:
        return self.actions[ActionRebootSystemV2.IID] # type: ignore[no-any-return]

    # 登出
    def action_logout_v2(self) -> ActionLogoutV2:
        return self.actions[ActionLogoutV2.IID] # type: ignore[no-any-return]

    # 熄屏
    def action_screen_off_v2(self) -> ActionScreenOffV2:
        return self.actions[ActionScreenOffV2.IID] # type: ignore[no-any-return]

    # 亮屏
    def action_screen_on_v2(self) -> ActionScreenOnV2:
        return self.actions[ActionScreenOnV2.IID] # type: ignore[no-any-return]


