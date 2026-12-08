from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._remotecontrol.service_remote_control import ServiceRemoteControl
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._towelrack.service_towel_rack import ServiceTowelRack
from ._faultalarm.service_fault_alarm import ServiceFaultAlarm

# 智能毛巾架
@register_device
class DeviceJzM18pro(DeviceController):
    TYPE: str = "urn:jd-spec:device:smart-towel-rack:00000a41:jdsjxx:jz-m18pro:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Towel Rack"
        self.description["zh-CN"] = "智能毛巾架"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceRemoteControl.IID] = ServiceRemoteControl()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceTowelRack.IID] = ServiceTowelRack()
        self.services[ServiceFaultAlarm.IID] = ServiceFaultAlarm()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # mcu信息
    def service_mcu_information(self) -> ServiceMcuInformation:
        return self.services[ServiceMcuInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # 远程控制
    def service_remote_control(self) -> ServiceRemoteControl:
        return self.services[ServiceRemoteControl.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 毛巾架
    def service_towel_rack(self) -> ServiceTowelRack:
        return self.services[ServiceTowelRack.IID] # type: ignore[no-any-return]

    # 异常报警
    def service_fault_alarm(self) -> ServiceFaultAlarm:
        return self.services[ServiceFaultAlarm.IID] # type: ignore[no-any-return]

