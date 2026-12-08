from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._joyinside.service_joyinside import ServiceJoyinside
from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._remotecontrol.service_remote_control import ServiceRemoteControl
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._dialogue.service_dialogue import ServiceDialogue
from ._waterheater.service_water_heater import ServiceWaterHeater
from ._fault.service_fault import ServiceFault

# 电热水器
@register_device
class DeviceA6prox(DeviceController):
    TYPE: str = "urn:jd-spec:device:storage-water-heater:00502a01:vanward:a6prox:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Water Heater"
        self.description["zh-CN"] = "电热水器"

        self.services[ServiceJoyinside.IID] = ServiceJoyinside()
        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceRemoteControl.IID] = ServiceRemoteControl()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceDialogue.IID] = ServiceDialogue()
        self.services[ServiceWaterHeater.IID] = ServiceWaterHeater()
        self.services[ServiceFault.IID] = ServiceFault()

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

    # 远程控制
    def service_remote_control(self) -> ServiceRemoteControl:
        return self.services[ServiceRemoteControl.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 对话
    def service_dialogue(self) -> ServiceDialogue:
        return self.services[ServiceDialogue.IID] # type: ignore[no-any-return]

    # 热水器
    def service_water_heater(self) -> ServiceWaterHeater:
        return self.services[ServiceWaterHeater.IID] # type: ignore[no-any-return]

    # 异常报警
    def service_fault(self) -> ServiceFault:
        return self.services[ServiceFault.IID] # type: ignore[no-any-return]

