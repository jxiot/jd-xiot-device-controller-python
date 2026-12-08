from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._bathheater.service_bath_heater import ServiceBathHeater
from ._light1026.service_light1026 import ServiceLight1026
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._light1027.service_light1027 import ServiceLight1027
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._heartbeat.service_heartbeat import ServiceHeartbeat

# 智能浴霸
@register_device
class DeviceZc233603302(DeviceController):
    TYPE: str = "urn:jd-spec:device:bath-heater:0000a028:fszckj008:zc2336033-02:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Bathroom Heater"
        self.description["zh-CN"] = "智能浴霸"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceBathHeater.IID] = ServiceBathHeater()
        self.services[ServiceLight1026.IID] = ServiceLight1026()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceLight1027.IID] = ServiceLight1027()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceHeartbeat.IID] = ServiceHeartbeat()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 浴霸
    def service_bath_heater(self) -> ServiceBathHeater:
        return self.services[ServiceBathHeater.IID] # type: ignore[no-any-return]

    # 灯
    def service_light1026(self) -> ServiceLight1026:
        return self.services[ServiceLight1026.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # 风扇
    def service_light1027(self) -> ServiceLight1027:
        return self.services[ServiceLight1027.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 蓝牙心跳
    def service_heartbeat(self) -> ServiceHeartbeat:
        return self.services[ServiceHeartbeat.IID] # type: ignore[no-any-return]

