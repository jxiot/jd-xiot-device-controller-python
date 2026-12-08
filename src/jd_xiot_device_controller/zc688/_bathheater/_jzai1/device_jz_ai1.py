from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._joyinside.service_joyinside import ServiceJoyinside
from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._bathheater.service_bath_heater import ServiceBathHeater
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._light.service_light import ServiceLight
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._nightlight.service_night_light import ServiceNightLight
from ._microphone.service_microphone import ServiceMicrophone
from ._otamanagement.service_ota_management import ServiceOtaManagement

# 智能浴霸
@register_device
class DeviceJzAi1(DeviceController):
    TYPE: str = "urn:jd-spec:device:bath-heater:0000a028:zc688:jz-ai1:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Bathroom Heater"
        self.description["zh-CN"] = "智能浴霸"

        self.services[ServiceJoyinside.IID] = ServiceJoyinside()
        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceBathHeater.IID] = ServiceBathHeater()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceLight.IID] = ServiceLight()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceNightLight.IID] = ServiceNightLight()
        self.services[ServiceMicrophone.IID] = ServiceMicrophone()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()

    # JoyInside
    def service_joyinside(self) -> ServiceJoyinside:
        return self.services[ServiceJoyinside.IID] # type: ignore[no-any-return]

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 浴霸
    def service_bath_heater(self) -> ServiceBathHeater:
        return self.services[ServiceBathHeater.IID] # type: ignore[no-any-return]

    # 扬声器
    def service_speaker(self) -> ServiceSpeaker:
        return self.services[ServiceSpeaker.IID] # type: ignore[no-any-return]

    # mcu信息
    def service_mcu_information(self) -> ServiceMcuInformation:
        return self.services[ServiceMcuInformation.IID] # type: ignore[no-any-return]

    # 灯
    def service_light(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # 夜灯
    def service_night_light(self) -> ServiceNightLight:
        return self.services[ServiceNightLight.IID] # type: ignore[no-any-return]

    # 麦克风
    def service_microphone(self) -> ServiceMicrophone:
        return self.services[ServiceMicrophone.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

