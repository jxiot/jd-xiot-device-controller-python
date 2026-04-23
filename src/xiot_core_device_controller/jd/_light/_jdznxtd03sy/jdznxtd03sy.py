from ....device_mapping import register_device

from xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from xiot_core.support.typedef.controller.device_controller import DeviceController

from ._moduleinformation.module_information import ModuleInformation
from ._deviceinformation.device_information import DeviceInformation
from ._heartbeat.heartbeat import Heartbeat
from ._light.light import Light
from ._repeater.repeater import Repeater
from ._locknetwork.lock_network import LockNetwork
from ._groupmanagement.group_management import GroupManagement
from ._interaction.interaction import Interaction
from ._alarmservice.alarm_service import AlarmService
from ._debug.debug import Debug

# 磁吸轨道折叠格栅灯
@register_device
class Jdznxtd03sy(DeviceController):
    TYPE: str = "urn:jd-spec:device:light:00000012:jd:jdznxtd03sy:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Magnetic track folding grille light"
        self.description["zh-CN"] = "磁吸轨道折叠格栅灯"

        self.services[ModuleInformation.IID] = ModuleInformation()
        self.services[DeviceInformation.IID] = DeviceInformation()
        self.services[Heartbeat.IID] = Heartbeat()
        self.services[Light.IID] = Light()
        self.services[Repeater.IID] = Repeater()
        self.services[LockNetwork.IID] = LockNetwork()
        self.services[GroupManagement.IID] = GroupManagement()
        self.services[Interaction.IID] = Interaction()
        self.services[AlarmService.IID] = AlarmService()
        self.services[Debug.IID] = Debug()

    # 模组信息
    def module_information_(self) -> ModuleInformation:
        return self.services[ModuleInformation.IID] # type: ignore[no-any-return]

    # 设备信息
    def device_information_(self) -> DeviceInformation:
        return self.services[DeviceInformation.IID] # type: ignore[no-any-return]

    # 心跳
    def heartbeat_(self) -> Heartbeat:
        return self.services[Heartbeat.IID] # type: ignore[no-any-return]

    # 灯
    def light_(self) -> Light:
        return self.services[Light.IID] # type: ignore[no-any-return]

    # 中继
    def repeater_(self) -> Repeater:
        return self.services[Repeater.IID] # type: ignore[no-any-return]

    # 锁定配网
    def lock_network_(self) -> LockNetwork:
        return self.services[LockNetwork.IID] # type: ignore[no-any-return]

    # 组管理
    def group_management_(self) -> GroupManagement:
        return self.services[GroupManagement.IID] # type: ignore[no-any-return]

    # 本地自动化设置
    def interaction_(self) -> Interaction:
        return self.services[Interaction.IID] # type: ignore[no-any-return]

    # 报警服务
    def alarm_service_(self) -> AlarmService:
        return self.services[AlarmService.IID] # type: ignore[no-any-return]

    # 调试
    def debug_(self) -> Debug:
        return self.services[Debug.IID] # type: ignore[no-any-return]

