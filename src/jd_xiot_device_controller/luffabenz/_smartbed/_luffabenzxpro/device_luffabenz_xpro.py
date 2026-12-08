from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._remotecontrol.service_remote_control import ServiceRemoteControl
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._basicadjustment.service_basic_adjustment import ServiceBasicAdjustment
from ._mattressmassage.service_mattress_massage import ServiceMattressMassage
from ._light.service_light import ServiceLight
from ._fixeddurationtimer.service_fixed_duration_timer import ServiceFixedDurationTimer

# 智能床
@register_device
class DeviceLuffabenzXpro(DeviceController):
    TYPE: str = "urn:jd-spec:device:smart-bed:0000a401:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Bed"
        self.description["zh-CN"] = "智能床"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceRemoteControl.IID] = ServiceRemoteControl()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceBasicAdjustment.IID] = ServiceBasicAdjustment()
        self.services[ServiceMattressMassage.IID] = ServiceMattressMassage()
        self.services[ServiceLight.IID] = ServiceLight()
        self.services[ServiceFixedDurationTimer.IID] = ServiceFixedDurationTimer()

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

    # 远程控制
    def service_remote_control(self) -> ServiceRemoteControl:
        return self.services[ServiceRemoteControl.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 床垫
    def service_basic_adjustment(self) -> ServiceBasicAdjustment:
        return self.services[ServiceBasicAdjustment.IID] # type: ignore[no-any-return]

    # 床垫按摩服务
    def service_mattress_massage(self) -> ServiceMattressMassage:
        return self.services[ServiceMattressMassage.IID] # type: ignore[no-any-return]

    # 夜灯
    def service_light(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

    # 定时躺平
    def service_fixed_duration_timer(self) -> ServiceFixedDurationTimer:
        return self.services[ServiceFixedDurationTimer.IID] # type: ignore[no-any-return]

