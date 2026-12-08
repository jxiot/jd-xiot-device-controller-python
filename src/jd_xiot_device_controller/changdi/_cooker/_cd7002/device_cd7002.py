from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._cooker.service_cooker import ServiceCooker
from ._light.service_light import ServiceLight
from ._mixing.service_mixing import ServiceMixing
from ._weighing.service_weighing import ServiceWeighing
from ._errorstatus.service_error_status import ServiceErrorStatus

# 智能厨师机
@register_device
class DeviceCd7002(DeviceController):
    TYPE: str = "urn:jd-spec:device:cooker:0000a00b:changdi:cd7002:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Cooking Machine"
        self.description["zh-CN"] = "智能厨师机"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceCooker.IID] = ServiceCooker()
        self.services[ServiceLight.IID] = ServiceLight()
        self.services[ServiceMixing.IID] = ServiceMixing()
        self.services[ServiceWeighing.IID] = ServiceWeighing()
        self.services[ServiceErrorStatus.IID] = ServiceErrorStatus()

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # mcu信息
    def service_mcu_information(self) -> ServiceMcuInformation:
        return self.services[ServiceMcuInformation.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 厨师机
    def service_cooker(self) -> ServiceCooker:
        return self.services[ServiceCooker.IID] # type: ignore[no-any-return]

    # 灯
    def service_light(self) -> ServiceLight:
        return self.services[ServiceLight.IID] # type: ignore[no-any-return]

    # 搅拌功能
    def service_mixing(self) -> ServiceMixing:
        return self.services[ServiceMixing.IID] # type: ignore[no-any-return]

    # 称重功能
    def service_weighing(self) -> ServiceWeighing:
        return self.services[ServiceWeighing.IID] # type: ignore[no-any-return]

    # 异常状态
    def service_error_status(self) -> ServiceErrorStatus:
        return self.services[ServiceErrorStatus.IID] # type: ignore[no-any-return]

