from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._heartbeat.service_heartbeat import ServiceHeartbeat
from ._toilet.service_toilet import ServiceToilet

# 马桶
@register_device
class DeviceJce723aJd(DeviceController):
    TYPE: str = "urn:jd-spec:device:toilet:0000a02e:hegii:jce723a-jd:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Toilet"
        self.description["zh-CN"] = "马桶"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceHeartbeat.IID] = ServiceHeartbeat()
        self.services[ServiceToilet.IID] = ServiceToilet()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 蓝牙心跳
    def service_heartbeat(self) -> ServiceHeartbeat:
        return self.services[ServiceHeartbeat.IID] # type: ignore[no-any-return]

    # 马桶
    def service_toilet(self) -> ServiceToilet:
        return self.services[ServiceToilet.IID] # type: ignore[no-any-return]

