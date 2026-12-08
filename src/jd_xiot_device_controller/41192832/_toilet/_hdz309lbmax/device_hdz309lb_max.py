from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._toiletmain.service_toilet_main import ServiceToiletMain
from ._exception.service_exception import ServiceException
from ._ambientlight.service_ambient_light import ServiceAmbientLight
from ._nightlight.service_night_light import ServiceNightLight

# 智能马桶
@register_device
class DeviceHdz309lbMax(DeviceController):
    TYPE: str = "urn:jd-spec:device:toilet:0000a02e:41192832:hdz309lb-max:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "JD Smart Toilet"
        self.description["zh-CN"] = "智能马桶"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceToiletMain.IID] = ServiceToiletMain()
        self.services[ServiceException.IID] = ServiceException()
        self.services[ServiceAmbientLight.IID] = ServiceAmbientLight()
        self.services[ServiceNightLight.IID] = ServiceNightLight()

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

    # 马桶
    def service_toilet_main(self) -> ServiceToiletMain:
        return self.services[ServiceToiletMain.IID] # type: ignore[no-any-return]

    # 异常
    def service_exception(self) -> ServiceException:
        return self.services[ServiceException.IID] # type: ignore[no-any-return]

    # 氛围灯
    def service_ambient_light(self) -> ServiceAmbientLight:
        return self.services[ServiceAmbientLight.IID] # type: ignore[no-any-return]

    # 夜灯
    def service_night_light(self) -> ServiceNightLight:
        return self.services[ServiceNightLight.IID] # type: ignore[no-any-return]

