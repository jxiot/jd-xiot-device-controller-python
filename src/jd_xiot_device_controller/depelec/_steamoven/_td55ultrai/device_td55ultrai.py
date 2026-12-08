from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._light.service_light import ServiceLight
from ._cooking.service_cooking import ServiceCooking
from ._faultalarm.service_fault_alarm import ServiceFaultAlarm

# 蒸烤箱
@register_device
class DeviceTd55ultrai(DeviceController):
    TYPE: str = "urn:jd-spec:device:steam-oven:0000b301:depelec:td55ultrai:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Steam Oven"
        self.description["zh-CN"] = "蒸烤箱"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceLight.IID] = ServiceLight()
        self.services[ServiceCooking.IID] = ServiceCooking()
        self.services[ServiceFaultAlarm.IID] = ServiceFaultAlarm()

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

    # 烤箱灯
    def service_light(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

    # 烹饪
    def service_cooking(self) -> ServiceCooking:
        return self.services[ServiceCooking.IID] # type: ignore[no-any-return]

    # 故障报警
    def service_fault_alarm(self) -> ServiceFaultAlarm:
        return self.services[ServiceFaultAlarm.IID] # type: ignore[no-any-return]

