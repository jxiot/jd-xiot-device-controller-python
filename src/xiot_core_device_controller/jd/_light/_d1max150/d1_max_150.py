from ....device_mapping import register_device

from xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.device_information import DeviceInformation
from ._speaker.speaker import Speaker
from ._mcuinformation.mcu_information import McuInformation
from ._wificonnectivity.wifi_connectivity import WifiConnectivity
from ._otamanagement.ota_management import OtaManagement
from ._light.light import Light

# joyInside light
@register_device
class D1Max150(DeviceController):
    TYPE: str = "urn:jd-spec:device:light:00000012:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "joyInside light"
        self.description["zh-CN"] = "joyInside light"

        self.services[DeviceInformation.IID] = DeviceInformation()
        self.services[Speaker.IID] = Speaker()
        self.services[McuInformation.IID] = McuInformation()
        self.services[WifiConnectivity.IID] = WifiConnectivity()
        self.services[OtaManagement.IID] = OtaManagement()
        self.services[Light.IID] = Light()

    # 设备信息
    def device_information_(self) -> DeviceInformation:
        return self.services[DeviceInformation.IID] # type: ignore[no-any-return]

    # 扬声器
    def speaker_(self) -> Speaker:
        return self.services[Speaker.IID] # type: ignore[no-any-return]

    # mcu信息
    def mcu_information_(self) -> McuInformation:
        return self.services[McuInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def wifi_connectivity_(self) -> WifiConnectivity:
        return self.services[WifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def ota_management_(self) -> OtaManagement:
        return self.services[OtaManagement.IID] # type: ignore[no-any-return]

    # 灯
    def light_(self) -> Light:
        return self.services[Light.IID] # type: ignore[no-any-return]

