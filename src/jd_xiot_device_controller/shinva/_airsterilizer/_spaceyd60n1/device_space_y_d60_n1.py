from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._timer.service_timer import ServiceTimer
from ._airsterilizercontrol.service_air_sterilizer_control import ServiceAirSterilizerControl
from ._faultalarm.service_fault_alarm import ServiceFaultAlarm
from ._airqualitysensor.service_air_quality_sensor import ServiceAirQualitySensor
from ._devicetimer.service_device_timer import ServiceDeviceTimer

# 空气消毒机
@register_device
class DeviceSpaceYD60N1(DeviceController):
    TYPE: str = "urn:jd-spec:device:air-sterilizer:0000dd01:shinva:space-y-d60-n1:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Air Sterilizer"
        self.description["zh-CN"] = "空气消毒机"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceTimer.IID] = ServiceTimer()
        self.services[ServiceAirSterilizerControl.IID] = ServiceAirSterilizerControl()
        self.services[ServiceFaultAlarm.IID] = ServiceFaultAlarm()
        self.services[ServiceAirQualitySensor.IID] = ServiceAirQualitySensor()
        self.services[ServiceDeviceTimer.IID] = ServiceDeviceTimer()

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

    # 空气消毒器
    def service_air_sterilizer_control(self) -> ServiceAirSterilizerControl:
        return self.services[ServiceAirSterilizerControl.IID] # type: ignore[no-any-return]

    # 故障报警
    def service_fault_alarm(self) -> ServiceFaultAlarm:
        return self.services[ServiceFaultAlarm.IID] # type: ignore[no-any-return]

    # 空气质量传感器
    def service_air_quality_sensor(self) -> ServiceAirQualitySensor:
        return self.services[ServiceAirQualitySensor.IID] # type: ignore[no-any-return]

    # 设备定时
    def service_device_timer(self) -> ServiceDeviceTimer:
        return self.services[ServiceDeviceTimer.IID] # type: ignore[no-any-return]

