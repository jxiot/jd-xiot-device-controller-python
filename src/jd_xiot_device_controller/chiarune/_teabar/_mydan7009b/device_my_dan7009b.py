from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._kettle1009.service_kettle1009 import ServiceKettle1009
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._kettle1011.service_kettle1011 import ServiceKettle1011
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._filter.service_filter import ServiceFilter
from ._teabar.service_tea_bar import ServiceTeaBar
from ._refrigerator.service_refrigerator import ServiceRefrigerator

# 茶吧机
@register_device
class DeviceMyDan7009b(DeviceController):
    TYPE: str = "urn:jd-spec:device:teabar:0000a0eb:chiarune:my-dan7009b:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Tea Bar"
        self.description["zh-CN"] = "茶吧机"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceKettle1009.IID] = ServiceKettle1009()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceKettle1011.IID] = ServiceKettle1011()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceFilter.IID] = ServiceFilter()
        self.services[ServiceTeaBar.IID] = ServiceTeaBar()
        self.services[ServiceRefrigerator.IID] = ServiceRefrigerator()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 扬声器
    def service_speaker(self) -> ServiceSpeaker:
        return self.services[ServiceSpeaker.IID] # type: ignore[no-any-return]

    # 左水壶
    def service_kettle1009(self) -> ServiceKettle1009:
        return self.services[ServiceKettle1009.IID] # type: ignore[no-any-return]

    # mcu信息
    def service_mcu_information(self) -> ServiceMcuInformation:
        return self.services[ServiceMcuInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # 右水壶
    def service_kettle1011(self) -> ServiceKettle1011:
        return self.services[ServiceKettle1011.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 矿化芯
    def service_filter(self) -> ServiceFilter:
        return self.services[ServiceFilter.IID] # type: ignore[no-any-return]

    # 茶吧机
    def service_tea_bar(self) -> ServiceTeaBar:
        return self.services[ServiceTeaBar.IID] # type: ignore[no-any-return]

    # 制冷器
    def service_refrigerator(self) -> ServiceRefrigerator:
        return self.services[ServiceRefrigerator.IID] # type: ignore[no-any-return]

