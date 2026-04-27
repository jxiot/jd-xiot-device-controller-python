from ....device_mapping import register_device

from xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from xiot_core.support.typedef.controller.device_controller import DeviceController

from ._moduleinformation.service_module_information import ServiceModuleInformation
from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._heartbeat.service_heartbeat import ServiceHeartbeat
from ._repeater.service_repeater import ServiceRepeater
from ._indicatorlight.service_indicator_light import ServiceIndicatorLight
from ._interaction.service_interaction import ServiceInteraction
from ._switch.service_switch import ServiceSwitch
from ._remotecontrol.service_remote_control import ServiceRemoteControl
from ._multiswitchcontrol.service_multi_switch_control import ServiceMultiSwitchControl

# 开关Pro单开
@register_device
class DeviceJdzn1kg04lf(DeviceController):
    TYPE: str = "urn:jd-spec:device:switch:0000000a:jd:jdzn1kg04lf:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "PSwitch01"
        self.description["zh-CN"] = "开关Pro单开"

        self.services[ServiceModuleInformation.IID] = ServiceModuleInformation()
        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceHeartbeat.IID] = ServiceHeartbeat()
        self.services[ServiceRepeater.IID] = ServiceRepeater()
        self.services[ServiceIndicatorLight.IID] = ServiceIndicatorLight()
        self.services[ServiceInteraction.IID] = ServiceInteraction()
        self.services[ServiceSwitch.IID] = ServiceSwitch()
        self.services[ServiceRemoteControl.IID] = ServiceRemoteControl()
        self.services[ServiceMultiSwitchControl.IID] = ServiceMultiSwitchControl()

    # 模组信息
    def service_module_information_(self) -> ServiceModuleInformation:
        return self.services[ServiceModuleInformation.IID] # type: ignore[no-any-return]

    # 设备信息
    def service_device_information_(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 心跳
    def service_heartbeat_(self) -> ServiceHeartbeat:
        return self.services[ServiceHeartbeat.IID] # type: ignore[no-any-return]

    # 中继
    def service_repeater_(self) -> ServiceRepeater:
        return self.services[ServiceRepeater.IID] # type: ignore[no-any-return]

    # 指示灯
    def service_indicator_light_(self) -> ServiceIndicatorLight:
        return self.services[ServiceIndicatorLight.IID] # type: ignore[no-any-return]

    # 本地自动化设置
    def service_interaction_(self) -> ServiceInteraction:
        return self.services[ServiceInteraction.IID] # type: ignore[no-any-return]

    # 开关
    def service_switch_(self) -> ServiceSwitch:
        return self.services[ServiceSwitch.IID] # type: ignore[no-any-return]

    # 按键
    def service_remote_control_(self) -> ServiceRemoteControl:
        return self.services[ServiceRemoteControl.IID] # type: ignore[no-any-return]

    # 多路开关控制
    def service_multi_switch_control_(self) -> ServiceMultiSwitchControl:
        return self.services[ServiceMultiSwitchControl.IID] # type: ignore[no-any-return]

