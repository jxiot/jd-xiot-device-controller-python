from ....device_mapping import register_device

from xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from xiot_core.support.typedef.controller.device_controller import DeviceController

from ._moduleinformation.module_information import ModuleInformation
from ._deviceinformation.device_information import DeviceInformation
from ._heartbeat.heartbeat import Heartbeat
from ._repeater.repeater import Repeater
from ._indicatorlight.indicator_light import IndicatorLight
from ._interaction.interaction import Interaction
from ._switch.switch import Switch
from ._remotecontrol.remote_control import RemoteControl
from ._multiswitchcontrol.multi_switch_control import MultiSwitchControl

# 开关Pro单开
@register_device
class Jdzn1kg04lf(DeviceController):
    TYPE: str = "urn:jd-spec:device:switch:0000000a:jd:jdzn1kg04lf:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "PSwitch01"
        self.description["zh-CN"] = "开关Pro单开"

        self.services[ModuleInformation.IID] = ModuleInformation()
        self.services[DeviceInformation.IID] = DeviceInformation()
        self.services[Heartbeat.IID] = Heartbeat()
        self.services[Repeater.IID] = Repeater()
        self.services[IndicatorLight.IID] = IndicatorLight()
        self.services[Interaction.IID] = Interaction()
        self.services[Switch.IID] = Switch()
        self.services[RemoteControl.IID] = RemoteControl()
        self.services[MultiSwitchControl.IID] = MultiSwitchControl()

    # 模组信息
    def module_information_(self) -> ModuleInformation:
        return self.services[ModuleInformation.IID] # type: ignore[no-any-return]

    # 设备信息
    def device_information_(self) -> DeviceInformation:
        return self.services[DeviceInformation.IID] # type: ignore[no-any-return]

    # 心跳
    def heartbeat_(self) -> Heartbeat:
        return self.services[Heartbeat.IID] # type: ignore[no-any-return]

    # 中继
    def repeater_(self) -> Repeater:
        return self.services[Repeater.IID] # type: ignore[no-any-return]

    # 指示灯
    def indicator_light_(self) -> IndicatorLight:
        return self.services[IndicatorLight.IID] # type: ignore[no-any-return]

    # 本地自动化设置
    def interaction_(self) -> Interaction:
        return self.services[Interaction.IID] # type: ignore[no-any-return]

    # 开关
    def switch_(self) -> Switch:
        return self.services[Switch.IID] # type: ignore[no-any-return]

    # 按键
    def remote_control_(self) -> RemoteControl:
        return self.services[RemoteControl.IID] # type: ignore[no-any-return]

    # 多路开关控制
    def multi_switch_control_(self) -> MultiSwitchControl:
        return self.services[MultiSwitchControl.IID] # type: ignore[no-any-return]

