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
from ._smartcup.service_smart_cup import ServiceSmartCup
from ._battery.service_battery import ServiceBattery
from ._photo.service_photo import ServicePhoto
from ._display.service_display import ServiceDisplay
from ._alarm.service_alarm import ServiceAlarm

# AI智能水杯
@register_device
class DeviceHdm45016Debug(DeviceController):
    TYPE: str = "urn:jd-spec:device:smart-cup:0000d201:haers:hdm_450_16_debug:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "An AI smart cup "
        self.description["zh-CN"] = "AI智能水杯"

        self.services[ServiceJoyinside.IID] = ServiceJoyinside()
        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceRemoteControl.IID] = ServiceRemoteControl()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceSmartCup.IID] = ServiceSmartCup()
        self.services[ServiceBattery.IID] = ServiceBattery()
        self.services[ServicePhoto.IID] = ServicePhoto()
        self.services[ServiceDisplay.IID] = ServiceDisplay()
        self.services[ServiceAlarm.IID] = ServiceAlarm()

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

    # 水杯
    def service_smart_cup(self) -> ServiceSmartCup:
        return self.services[ServiceSmartCup.IID] # type: ignore[no-any-return]

    # 电池
    def service_battery(self) -> ServiceBattery:
        return self.services[ServiceBattery.IID] # type: ignore[no-any-return]

    # 图片
    def service_photo(self) -> ServicePhoto:
        return self.services[ServicePhoto.IID] # type: ignore[no-any-return]

    # 数显
    def service_display(self) -> ServiceDisplay:
        return self.services[ServiceDisplay.IID] # type: ignore[no-any-return]

    # 异常报警
    def service_alarm(self) -> ServiceAlarm:
        return self.services[ServiceAlarm.IID] # type: ignore[no-any-return]

