from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._joyinside.service_joyinside import ServiceJoyinside
from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._mattress.service_mattress import ServiceMattress
from ._favoritemanagement.service_favorite_management import ServiceFavoriteManagement
from ._light.service_light import ServiceLight

# 智能床
@register_device
class DeviceTkCareProV1(DeviceController):
    TYPE: str = "urn:jd-spec:device:smart-bed:0000a401:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Bed"
        self.description["zh-CN"] = "智能床"

        self.services[ServiceJoyinside.IID] = ServiceJoyinside()
        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceMattress.IID] = ServiceMattress()
        self.services[ServiceFavoriteManagement.IID] = ServiceFavoriteManagement()
        self.services[ServiceLight.IID] = ServiceLight()

    # JoyInside
    def service_joyinside(self) -> ServiceJoyinside:
        return self.services[ServiceJoyinside.IID] # type: ignore[no-any-return]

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

    # 床垫
    def service_mattress(self) -> ServiceMattress:
        return self.services[ServiceMattress.IID] # type: ignore[no-any-return]

    # 收藏管理
    def service_favorite_management(self) -> ServiceFavoriteManagement:
        return self.services[ServiceFavoriteManagement.IID] # type: ignore[no-any-return]

    # 床底灯
    def service_light(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

