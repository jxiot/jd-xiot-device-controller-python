from ....device_mapping import register_device

from xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from xiot_core.support.typedef.controller.device_controller import DeviceController

from ._moduleinformation.module_information import ModuleInformation
from ._deviceinformation.device_information import DeviceInformation
from ._heartbeat.heartbeat import Heartbeat
from ._repeater.repeater import Repeater
from ._indicatorlight.indicator_light import IndicatorLight
from ._interaction.interaction import Interaction
from ._switch6.switch6 import Switch6
from ._switch7.switch7 import Switch7
from ._multiswitchcontrol.multi_switch_control import MultiSwitchControl
from ._switch8.switch8 import Switch8
from ._remotecontrol9.remote_control9 import RemoteControl9
from ._remotecontrol10.remote_control10 import RemoteControl10
from ._remotecontrol11.remote_control11 import RemoteControl11

# 开关Pro三开
@register_device
class Jdzn3kg06lf(DeviceController):
    TYPE: str = "urn:jd-spec:device:switch:0000000a:jd:jdzn3kg06lf:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "PSwitch03"
        self.description["zh-CN"] = "开关Pro三开"

        self.services[ModuleInformation.IID] = ModuleInformation()
        self.services[DeviceInformation.IID] = DeviceInformation()
        self.services[Heartbeat.IID] = Heartbeat()
        self.services[Repeater.IID] = Repeater()
        self.services[IndicatorLight.IID] = IndicatorLight()
        self.services[Interaction.IID] = Interaction()
        self.services[Switch6.IID] = Switch6()
        self.services[Switch7.IID] = Switch7()
        self.services[MultiSwitchControl.IID] = MultiSwitchControl()
        self.services[Switch8.IID] = Switch8()
        self.services[RemoteControl9.IID] = RemoteControl9()
        self.services[RemoteControl10.IID] = RemoteControl10()
        self.services[RemoteControl11.IID] = RemoteControl11()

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

    # 左开关
    def switch6_(self) -> Switch6:
        return self.services[Switch6.IID] # type: ignore[no-any-return]

    # 中开关
    def switch7_(self) -> Switch7:
        return self.services[Switch7.IID] # type: ignore[no-any-return]

    # 多路开关控制
    def multi_switch_control_(self) -> MultiSwitchControl:
        return self.services[MultiSwitchControl.IID] # type: ignore[no-any-return]

    # 右开关
    def switch8_(self) -> Switch8:
        return self.services[Switch8.IID] # type: ignore[no-any-return]

    # 左键
    def remote_control9_(self) -> RemoteControl9:
        return self.services[RemoteControl9.IID] # type: ignore[no-any-return]

    # 中键
    def remote_control10_(self) -> RemoteControl10:
        return self.services[RemoteControl10.IID] # type: ignore[no-any-return]

    # 右键
    def remote_control11_(self) -> RemoteControl11:
        return self.services[RemoteControl11.IID] # type: ignore[no-any-return]

