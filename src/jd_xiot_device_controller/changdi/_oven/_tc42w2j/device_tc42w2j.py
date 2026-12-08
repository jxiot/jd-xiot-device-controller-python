from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._oven.service_oven import ServiceOven
from ._faultalarm.service_fault_alarm import ServiceFaultAlarm

# 智能烤箱
@register_device
class DeviceTc42w2j(DeviceController):
    TYPE: str = "urn:jd-spec:device:oven:00000031:changdi:tc42w2j:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Oven with Grill"
        self.description["zh-CN"] = "智能烤箱"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceOven.IID] = ServiceOven()
        self.services[ServiceFaultAlarm.IID] = ServiceFaultAlarm()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 电烤箱
    def service_oven(self) -> ServiceOven:
        return self.services[ServiceOven.IID] # type: ignore[no-any-return]

    # 异常报警
    def service_fault_alarm(self) -> ServiceFaultAlarm:
        return self.services[ServiceFaultAlarm.IID] # type: ignore[no-any-return]

