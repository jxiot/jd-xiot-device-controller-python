from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._waterheater.service_water_heater import ServiceWaterHeater
from ._fault.service_fault import ServiceFault

# 电热水器
@register_device
class DeviceAwh1286(DeviceController):
    TYPE: str = "urn:jd-spec:device:storage-water-heater:00502a01:deerma:awh1286:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Water Heater"
        self.description["zh-CN"] = "电热水器"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceWaterHeater.IID] = ServiceWaterHeater()
        self.services[ServiceFault.IID] = ServiceFault()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 热水器
    def service_water_heater(self) -> ServiceWaterHeater:
        return self.services[ServiceWaterHeater.IID] # type: ignore[no-any-return]

    # 故障信息
    def service_fault(self) -> ServiceFault:
        return self.services[ServiceFault.IID] # type: ignore[no-any-return]

