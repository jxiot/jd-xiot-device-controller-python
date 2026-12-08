from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._chaircontrol.service_chair_control import ServiceChairControl
from ._massageheatingmanagement.service_massage_heating_management import ServiceMassageHeatingManagement
from ._light.service_light import ServiceLight

# 智能按摩椅
@register_device
class DeviceA3250(DeviceController):
    TYPE: str = "urn:jd-spec:device:massage-chair:0000a001:irest:a3250:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Massage Chair"
        self.description["zh-CN"] = "智能按摩椅"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceChairControl.IID] = ServiceChairControl()
        self.services[ServiceMassageHeatingManagement.IID] = ServiceMassageHeatingManagement()
        self.services[ServiceLight.IID] = ServiceLight()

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

    # 按摩椅主控服务
    def service_chair_control(self) -> ServiceChairControl:
        return self.services[ServiceChairControl.IID] # type: ignore[no-any-return]

    # 按摩加热服务
    def service_massage_heating_management(self) -> ServiceMassageHeatingManagement:
        return self.services[ServiceMassageHeatingManagement.IID] # type: ignore[no-any-return]

    # 氛围灯
    def service_light(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

