from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_test1_v2 import ActionTest1V2
from .actions.action_test2_v2 import ActionTest2V2
from .actions.action_test3_v2 import ActionTest3V2
from .actions.action_test4_v2 import ActionTest4V2
from .actions.action_test5_v2 import ActionTest5V2


from .properties.property_red_v2 import PropertyRedV2
from .properties.property_green_v2 import PropertyGreenV2
from .properties.property_blue_v2 import PropertyBlueV2
from .properties.property_color4_v2 import PropertyColor4V2
from .properties.property_brightness_v2 import PropertyBrightnessV2
from .properties.property_hue_v2 import PropertyHueV2
from .properties.property_saturation_v2 import PropertySaturationV2
from .properties.property_color_temperature_v2 import PropertyColorTemperatureV2
from .properties.property_color9_v2 import PropertyColor9V2
from .properties.property_settings_v2 import PropertySettingsV2

# 测试服务
class ServiceTestV2(ServiceController):
    IID: int = 999
    TYPE: str = "urn:jd-spec:service:test:000000d1:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "TEST Service"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "测试服务"

        self.properties[PropertyRedV2.IID] = PropertyRedV2()
        self.properties[PropertyGreenV2.IID] = PropertyGreenV2()
        self.properties[PropertyBlueV2.IID] = PropertyBlueV2()
        self.properties[PropertyColor4V2.IID] = PropertyColor4V2()
        self.properties[PropertyBrightnessV2.IID] = PropertyBrightnessV2()
        self.properties[PropertyHueV2.IID] = PropertyHueV2()
        self.properties[PropertySaturationV2.IID] = PropertySaturationV2()
        self.properties[PropertyColorTemperatureV2.IID] = PropertyColorTemperatureV2()
        self.properties[PropertyColor9V2.IID] = PropertyColor9V2()
        self.properties[PropertySettingsV2.IID] = PropertySettingsV2()

        self.actions[ActionTest1V2.IID] = ActionTest1V2()
        self.actions[ActionTest2V2.IID] = ActionTest2V2()
        self.actions[ActionTest3V2.IID] = ActionTest3V2()
        self.actions[ActionTest4V2.IID] = ActionTest4V2()
        self.actions[ActionTest5V2.IID] = ActionTest5V2()


    # 红色
    def property_red_v2(self) -> PropertyRedV2:
        return self.properties[PropertyRedV2.IID] # type: ignore[no-any-return]

    # 绿色
    def property_green_v2(self) -> PropertyGreenV2:
        return self.properties[PropertyGreenV2.IID] # type: ignore[no-any-return]

    # 蓝色
    def property_blue_v2(self) -> PropertyBlueV2:
        return self.properties[PropertyBlueV2.IID] # type: ignore[no-any-return]

    # 颜色
    def property_color4_v2(self) -> PropertyColor4V2:
        return self.properties[PropertyColor4V2.IID] # type: ignore[no-any-return]

    # 亮度
    def property_brightness_v2(self) -> PropertyBrightnessV2:
        return self.properties[PropertyBrightnessV2.IID] # type: ignore[no-any-return]

    # 色度
    def property_hue_v2(self) -> PropertyHueV2:
        return self.properties[PropertyHueV2.IID] # type: ignore[no-any-return]

    # 饱和度
    def property_saturation_v2(self) -> PropertySaturationV2:
        return self.properties[PropertySaturationV2.IID] # type: ignore[no-any-return]

    # 色温
    def property_color_temperature_v2(self) -> PropertyColorTemperatureV2:
        return self.properties[PropertyColorTemperatureV2.IID] # type: ignore[no-any-return]

    # 颜色
    def property_color9_v2(self) -> PropertyColor9V2:
        return self.properties[PropertyColor9V2.IID] # type: ignore[no-any-return]

    # 设置
    def property_settings_v2(self) -> PropertySettingsV2:
        return self.properties[PropertySettingsV2.IID] # type: ignore[no-any-return]


    # 测试方法1（只有参数）
    def action_test1_v2(self) -> ActionTest1V2:
        return self.actions[ActionTest1V2.IID] # type: ignore[no-any-return]

    # 测试方法2（有参数、有结果）
    def action_test2_v2(self) -> ActionTest2V2:
        return self.actions[ActionTest2V2.IID] # type: ignore[no-any-return]

    # 测试方法3（组合属性）
    def action_test3_v2(self) -> ActionTest3V2:
        return self.actions[ActionTest3V2.IID] # type: ignore[no-any-return]

    # 测试方法4（组合属性）
    def action_test4_v2(self) -> ActionTest4V2:
        return self.actions[ActionTest4V2.IID] # type: ignore[no-any-return]

    # 测试方法5（嵌套组合属性）
    def action_test5_v2(self) -> ActionTest5V2:
        return self.actions[ActionTest5V2.IID] # type: ignore[no-any-return]


