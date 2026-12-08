from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._timer.service_timer import ServiceTimer
from ._airqualitysensor.service_air_quality_sensor import ServiceAirQualitySensor
from ._airpurifier.service_air_purifier import ServiceAirPurifier
from ._fault.service_fault import ServiceFault
from ._light.service_light import ServiceLight

# 空气净化器
@register_device
class DeviceKj900fX99(DeviceController):
    TYPE: str = "urn:jd-spec:device:air-purifier:0000a00c:meitai:kj900f-x99:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Air Purifier"
        self.description["zh-CN"] = "空气净化器"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceTimer.IID] = ServiceTimer()
        self.services[ServiceAirQualitySensor.IID] = ServiceAirQualitySensor()
        self.services[ServiceAirPurifier.IID] = ServiceAirPurifier()
        self.services[ServiceFault.IID] = ServiceFault()
        self.services[ServiceLight.IID] = ServiceLight()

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

    # 空气质量传感器
    def service_air_quality_sensor(self) -> ServiceAirQualitySensor:
        return self.services[ServiceAirQualitySensor.IID] # type: ignore[no-any-return]

    # 空气净化器
    def service_air_purifier(self) -> ServiceAirPurifier:
        return self.services[ServiceAirPurifier.IID] # type: ignore[no-any-return]

    # 故障
    def service_fault(self) -> ServiceFault:
        return self.services[ServiceFault.IID] # type: ignore[no-any-return]

    # 灯
    def service_light(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

