from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._shower.service_shower import ServiceShower
from ._fault.service_fault import ServiceFault
from ._battery.service_battery import ServiceBattery

# 智联淋浴花洒
@register_device
class DeviceHzwb9100P01gd(DeviceController):
    TYPE: str = "urn:jd-spec:device:shower:0000a0ed:41192832:hzwb9100-p01gd:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "shower head"
        self.description["zh-CN"] = "智联淋浴花洒"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceShower.IID] = ServiceShower()
        self.services[ServiceFault.IID] = ServiceFault()
        self.services[ServiceBattery.IID] = ServiceBattery()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 扬声器
    def service_speaker(self) -> ServiceSpeaker:
        return self.services[ServiceSpeaker.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 淋浴花洒
    def service_shower(self) -> ServiceShower:
        return self.services[ServiceShower.IID] # type: ignore[no-any-return]

    # 故障
    def service_fault(self) -> ServiceFault:
        return self.services[ServiceFault.IID] # type: ignore[no-any-return]

    # 电池
    def service_battery(self) -> ServiceBattery:
        return self.services[ServiceBattery.IID] # type: ignore[no-any-return]

