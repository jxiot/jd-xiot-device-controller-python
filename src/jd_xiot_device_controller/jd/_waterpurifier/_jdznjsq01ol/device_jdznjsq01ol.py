from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._heartbeat.service_heartbeat import ServiceHeartbeat
from ._waterpurifier.service_water_purifier import ServiceWaterPurifier
from ._filter1003.service_filter1003 import ServiceFilter1003
from ._filter1004.service_filter1004 import ServiceFilter1004

# 净水器
@register_device
class DeviceJdznjsq01ol(DeviceController):
    TYPE: str = "urn:jd-spec:device:water-purifier:00000020:jd:jdznjsq01ol:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Water Purifier"
        self.description["zh-CN"] = "净水器"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceHeartbeat.IID] = ServiceHeartbeat()
        self.services[ServiceWaterPurifier.IID] = ServiceWaterPurifier()
        self.services[ServiceFilter1003.IID] = ServiceFilter1003()
        self.services[ServiceFilter1004.IID] = ServiceFilter1004()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # mcu信息
    def service_mcu_information(self) -> ServiceMcuInformation:
        return self.services[ServiceMcuInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 蓝牙心跳
    def service_heartbeat(self) -> ServiceHeartbeat:
        return self.services[ServiceHeartbeat.IID] # type: ignore[no-any-return]

    # 净水
    def service_water_purifier(self) -> ServiceWaterPurifier:
        return self.services[ServiceWaterPurifier.IID] # type: ignore[no-any-return]

    # PCT滤芯
    def service_filter1003(self) -> ServiceFilter1003:
        return self.services[ServiceFilter1003.IID] # type: ignore[no-any-return]

    # RO滤芯
    def service_filter1004(self) -> ServiceFilter1004:
        return self.services[ServiceFilter1004.IID] # type: ignore[no-any-return]

