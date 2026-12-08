from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._heartbeat.service_heartbeat import ServiceHeartbeat
from ._hood.service_hood import ServiceHood
from ._light.service_light import ServiceLight
from ._fancontrol.service_fan_control import ServiceFanControl

# 烟机
@register_device
class DeviceCxw200J6058(DeviceController):
    TYPE: str = "urn:jd-spec:device:hood:0000a01b:vatti:cxw-200-j6058:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Hood"
        self.description["zh-CN"] = "烟机"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceHeartbeat.IID] = ServiceHeartbeat()
        self.services[ServiceHood.IID] = ServiceHood()
        self.services[ServiceLight.IID] = ServiceLight()
        self.services[ServiceFanControl.IID] = ServiceFanControl()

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

    # 烟机
    def service_hood(self) -> ServiceHood:
        return self.services[ServiceHood.IID] # type: ignore[no-any-return]

    # 灯
    def service_light(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

    # 风扇
    def service_fan_control(self) -> ServiceFanControl:
        return self.services[ServiceFanControl.IID] # type: ignore[no-any-return]

