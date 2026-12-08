from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._joyinside.service_joyinside import ServiceJoyinside
from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._timer.service_timer import ServiceTimer
from ._treadmill.service_treadmill import ServiceTreadmill
from ._faultalarm.service_fault_alarm import ServiceFaultAlarm

# 智能跑步机
@register_device
class DeviceJd001ultraAi(DeviceController):
    TYPE: str = "urn:jd-spec:device:treadmill:00000fd1:yijian:jd001ultra_ai:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Treadmill"
        self.description["zh-CN"] = "智能跑步机"

        self.services[ServiceJoyinside.IID] = ServiceJoyinside()
        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceTimer.IID] = ServiceTimer()
        self.services[ServiceTreadmill.IID] = ServiceTreadmill()
        self.services[ServiceFaultAlarm.IID] = ServiceFaultAlarm()

    # JoyInside
    def service_joyinside(self) -> ServiceJoyinside:
        return self.services[ServiceJoyinside.IID] # type: ignore[no-any-return]

    # 设备信息
    def service_device_information(self) -> ServiceDeviceInformation:
        return self.services[ServiceDeviceInformation.IID] # type: ignore[no-any-return]

    # 扬声器
    def service_speaker(self) -> ServiceSpeaker:
        return self.services[ServiceSpeaker.IID] # type: ignore[no-any-return]

    # 无线网络连接
    def service_wifi_connectivity(self) -> ServiceWifiConnectivity:
        return self.services[ServiceWifiConnectivity.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 定时器
    def service_timer(self) -> ServiceTimer:
        return self.services[ServiceTimer.IID] # type: ignore[no-any-return]

    # 跑步机
    def service_treadmill(self) -> ServiceTreadmill:
        return self.services[ServiceTreadmill.IID] # type: ignore[no-any-return]

    # 异常报警
    def service_fault_alarm(self) -> ServiceFaultAlarm:
        return self.services[ServiceFaultAlarm.IID] # type: ignore[no-any-return]

