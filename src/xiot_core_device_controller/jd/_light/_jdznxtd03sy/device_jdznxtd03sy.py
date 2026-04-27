from ....device_mapping import register_device

from xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from xiot_core.support.typedef.controller.device_controller import DeviceController

from ._moduleinformation.service_module_information import ServiceModuleInformation
from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._heartbeat.service_heartbeat import ServiceHeartbeat
from ._light.service_light import ServiceLight
from ._repeater.service_repeater import ServiceRepeater
from ._locknetwork.service_lock_network import ServiceLockNetwork
from ._groupmanagement.service_group_management import ServiceGroupManagement
from ._interaction.service_interaction import ServiceInteraction
from ._alarmservice.service_alarm_service import ServiceAlarmService
from ._debug.service_debug import ServiceDebug

# 磁吸轨道折叠格栅灯
@register_device
class DeviceJdznxtd03sy(DeviceController):
    TYPE: str = "urn:jd-spec:device:light:00000012:jd:jdznxtd03sy:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Magnetic track folding grille light"
        self.description["zh-CN"] = "磁吸轨道折叠格栅灯"

        self.services[ServiceModuleInformation.IID] = ServiceModuleInformation()
        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceHeartbeat.IID] = ServiceHeartbeat()
        self.services[ServiceLight.IID] = ServiceLight()
        self.services[ServiceRepeater.IID] = ServiceRepeater()
        self.services[ServiceLockNetwork.IID] = ServiceLockNetwork()
        self.services[ServiceGroupManagement.IID] = ServiceGroupManagement()
        self.services[ServiceInteraction.IID] = ServiceInteraction()
        self.services[ServiceAlarmService.IID] = ServiceAlarmService()
        self.services[ServiceDebug.IID] = ServiceDebug()

    # 模组信息
    def service_module_information_(self) -> ServiceModuleInformation:
        return self.services[ServiceModuleInformation.IID] # type: ignore[no-any-return]

    # 设备信息
    def service_device_information_(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 心跳
    def service_heartbeat_(self) -> ServiceHeartbeat:
        return self.services[ServiceHeartbeat.IID] # type: ignore[no-any-return]

    # 灯
    def service_light_(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

    # 中继
    def service_repeater_(self) -> ServiceRepeater:
        return self.services[ServiceRepeater.IID] # type: ignore[no-any-return]

    # 锁定配网
    def service_lock_network_(self) -> ServiceLockNetwork:
        return self.services[ServiceLockNetwork.IID] # type: ignore[no-any-return]

    # 组管理
    def service_group_management_(self) -> ServiceGroupManagement:
        return self.services[ServiceGroupManagement.IID] # type: ignore[no-any-return]

    # 本地自动化设置
    def service_interaction_(self) -> ServiceInteraction:
        return self.services[ServiceInteraction.IID] # type: ignore[no-any-return]

    # 报警服务
    def service_alarm_service_(self) -> ServiceAlarmService:
        return self.services[ServiceAlarmService.IID] # type: ignore[no-any-return]

    # 调试
    def service_debug_(self) -> ServiceDebug:
        return self.services[ServiceDebug.IID] # type: ignore[no-any-return]

