from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._timer.service_timer import ServiceTimer
from ._radiator.service_radiator import ServiceRadiator
from ._fault.service_fault import ServiceFault

# 取暖器
@register_device
class DeviceHyr22xgr(DeviceController):
    TYPE: str = "urn:jd-spec:device:radiator:0000df21:midea:hyr22xgr:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Radiator"
        self.description["zh-CN"] = "取暖器"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceTimer.IID] = ServiceTimer()
        self.services[ServiceRadiator.IID] = ServiceRadiator()
        self.services[ServiceFault.IID] = ServiceFault()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 扬声器
    def service_speaker(self) -> ServiceSpeaker:
        return self.services[ServiceSpeaker.IID] # type: ignore[no-any-return]

    # mcu信息
    def service_mcu_information(self) -> ServiceMcuInformation:
        return self.services[ServiceMcuInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 定时器
    def service_timer(self) -> ServiceTimer:
        return self.services[ServiceTimer.IID] # type: ignore[no-any-return]

    # 取暖器
    def service_radiator(self) -> ServiceRadiator:
        return self.services[ServiceRadiator.IID] # type: ignore[no-any-return]

    # 异常报警
    def service_fault(self) -> ServiceFault:
        return self.services[ServiceFault.IID] # type: ignore[no-any-return]

