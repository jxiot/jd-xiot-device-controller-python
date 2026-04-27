from ....device_mapping import register_device

from xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from xiot_core.support.typedef.controller.device_controller import DeviceController

from ._moduleinformation.service_module_information import ServiceModuleInformation
from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._heartbeat.service_heartbeat import ServiceHeartbeat
from ._repeater.service_repeater import ServiceRepeater
from ._indicatorlight.service_indicator_light import ServiceIndicatorLight
from ._interaction.service_interaction import ServiceInteraction
from ._switch6.service_switch6 import ServiceSwitch6
from ._switch7.service_switch7 import ServiceSwitch7
from ._multiswitchcontrol.service_multi_switch_control import ServiceMultiSwitchControl
from ._switch8.service_switch8 import ServiceSwitch8
from ._remotecontrol9.service_remote_control9 import ServiceRemoteControl9
from ._remotecontrol10.service_remote_control10 import ServiceRemoteControl10
from ._remotecontrol11.service_remote_control11 import ServiceRemoteControl11

# 开关Pro三开
@register_device
class DeviceJdzn3kg06lf(DeviceController):
    TYPE: str = "urn:jd-spec:device:switch:0000000a:jd:jdzn3kg06lf:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "PSwitch03"
        self.description["zh-CN"] = "开关Pro三开"

        self.services[ServiceModuleInformation.IID] = ServiceModuleInformation()
        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceHeartbeat.IID] = ServiceHeartbeat()
        self.services[ServiceRepeater.IID] = ServiceRepeater()
        self.services[ServiceIndicatorLight.IID] = ServiceIndicatorLight()
        self.services[ServiceInteraction.IID] = ServiceInteraction()
        self.services[ServiceSwitch6.IID] = ServiceSwitch6()
        self.services[ServiceSwitch7.IID] = ServiceSwitch7()
        self.services[ServiceMultiSwitchControl.IID] = ServiceMultiSwitchControl()
        self.services[ServiceSwitch8.IID] = ServiceSwitch8()
        self.services[ServiceRemoteControl9.IID] = ServiceRemoteControl9()
        self.services[ServiceRemoteControl10.IID] = ServiceRemoteControl10()
        self.services[ServiceRemoteControl11.IID] = ServiceRemoteControl11()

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

    # 左开关
    def service_switch6_(self) -> ServiceSwitch6:
        return self.services[ServiceSwitch6.IID] # type: ignore[no-any-return]

    # 中开关
    def service_switch7_(self) -> ServiceSwitch7:
        return self.services[ServiceSwitch7.IID] # type: ignore[no-any-return]

    # 多路开关控制
    def service_multi_switch_control_(self) -> ServiceMultiSwitchControl:
        return self.services[ServiceMultiSwitchControl.IID] # type: ignore[no-any-return]

    # 右开关
    def service_switch8_(self) -> ServiceSwitch8:
        return self.services[ServiceSwitch8.IID] # type: ignore[no-any-return]

    # 左键
    def service_remote_control9_(self) -> ServiceRemoteControl9:
        return self.services[ServiceRemoteControl9.IID] # type: ignore[no-any-return]

    # 中键
    def service_remote_control10_(self) -> ServiceRemoteControl10:
        return self.services[ServiceRemoteControl10.IID] # type: ignore[no-any-return]

    # 右键
    def service_remote_control11_(self) -> ServiceRemoteControl11:
        return self.services[ServiceRemoteControl11.IID] # type: ignore[no-any-return]

