from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_increase_the_temperature import ActionIncreaseTheTemperature
from .actions.action_decrease_the_temperature import ActionDecreaseTheTemperature


from .properties.property_on16 import PropertyOn16
from .properties.property_on1 import PropertyOn1
from .properties.property_buzzer import PropertyBuzzer
from .properties.property_gear import PropertyGear
from .properties.property_target_temperature import PropertyTargetTemperature
from .properties.property_digital_display import PropertyDigitalDisplay
from .properties.property_auto_shutdown_24h import PropertyAutoShutdown24h
from .properties.property_is_auto_shutdown_24h import PropertyIsAutoShutdown24h
from .properties.property_remote_permission import PropertyRemotePermission
from .properties.property_ambient_temperature import PropertyAmbientTemperature
from .properties.property_power import PropertyPower
from .properties.property_protocol_version import PropertyProtocolVersion

# 取暖器
class ServiceRadiator(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:radiator:00000001:midea:hyr22xgr:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Radiator"
        self.description["zh-CN"] = "取暖器"

        self.properties[PropertyOn16.IID] = PropertyOn16()
        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyBuzzer.IID] = PropertyBuzzer()
        self.properties[PropertyGear.IID] = PropertyGear()
        self.properties[PropertyTargetTemperature.IID] = PropertyTargetTemperature()
        self.properties[PropertyDigitalDisplay.IID] = PropertyDigitalDisplay()
        self.properties[PropertyAutoShutdown24h.IID] = PropertyAutoShutdown24h()
        self.properties[PropertyIsAutoShutdown24h.IID] = PropertyIsAutoShutdown24h()
        self.properties[PropertyRemotePermission.IID] = PropertyRemotePermission()
        self.properties[PropertyAmbientTemperature.IID] = PropertyAmbientTemperature()
        self.properties[PropertyPower.IID] = PropertyPower()
        self.properties[PropertyProtocolVersion.IID] = PropertyProtocolVersion()

        self.actions[ActionIncreaseTheTemperature.IID] = ActionIncreaseTheTemperature()
        self.actions[ActionDecreaseTheTemperature.IID] = ActionDecreaseTheTemperature()


    # 温控开关
    def property_on16(self) -> PropertyOn16:
        return self.properties[PropertyOn16.IID] # type: ignore[no-any-return]

    # 总开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 提示音开关
    def property_buzzer(self) -> PropertyBuzzer:
        return self.properties[PropertyBuzzer.IID] # type: ignore[no-any-return]

    # 运行档位
    def property_gear(self) -> PropertyGear:
        return self.properties[PropertyGear.IID] # type: ignore[no-any-return]

    # 目标温度
    def property_target_temperature(self) -> PropertyTargetTemperature:
        return self.properties[PropertyTargetTemperature.IID] # type: ignore[no-any-return]

    # 数显
    def property_digital_display(self) -> PropertyDigitalDisplay:
        return self.properties[PropertyDigitalDisplay.IID] # type: ignore[no-any-return]

    # 24小时无操作自动关机开关
    def property_auto_shutdown_24h(self) -> PropertyAutoShutdown24h:
        return self.properties[PropertyAutoShutdown24h.IID] # type: ignore[no-any-return]

    # 是否24小时无操作自动关机
    def property_is_auto_shutdown_24h(self) -> PropertyIsAutoShutdown24h:
        return self.properties[PropertyIsAutoShutdown24h.IID] # type: ignore[no-any-return]

    # 远程许可开关
    def property_remote_permission(self) -> PropertyRemotePermission:
        return self.properties[PropertyRemotePermission.IID] # type: ignore[no-any-return]

    # 环境温度
    def property_ambient_temperature(self) -> PropertyAmbientTemperature:
        return self.properties[PropertyAmbientTemperature.IID] # type: ignore[no-any-return]

    # 功率统计
    def property_power(self) -> PropertyPower:
        return self.properties[PropertyPower.IID] # type: ignore[no-any-return]

    # 协议版本号
    def property_protocol_version(self) -> PropertyProtocolVersion:
        return self.properties[PropertyProtocolVersion.IID] # type: ignore[no-any-return]


    # 调高温度
    def action_increase_the_temperature(self) -> ActionIncreaseTheTemperature:
        return self.actions[ActionIncreaseTheTemperature.IID] # type: ignore[no-any-return]

    # 调低温度
    def action_decrease_the_temperature(self) -> ActionDecreaseTheTemperature:
        return self.actions[ActionDecreaseTheTemperature.IID] # type: ignore[no-any-return]


