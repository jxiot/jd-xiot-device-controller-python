from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._scale.service_scale import ServiceScale
from ._battery.service_battery import ServiceBattery
from ._faultalarm.service_fault_alarm import ServiceFaultAlarm
from ._alarmclock.service_alarm_clock import ServiceAlarmClock

# 智能秤
@register_device
class DeviceIn4905whr(DeviceController):
    TYPE: str = "urn:jd-spec:device:scale:000040a1:zssjwsm:in4905whr:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Scale"
        self.description["zh-CN"] = "智能秤"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceScale.IID] = ServiceScale()
        self.services[ServiceBattery.IID] = ServiceBattery()
        self.services[ServiceFaultAlarm.IID] = ServiceFaultAlarm()
        self.services[ServiceAlarmClock.IID] = ServiceAlarmClock()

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

    # 电子秤
    def service_scale(self) -> ServiceScale:
        return self.services[ServiceScale.IID] # type: ignore[no-any-return]

    # 电池
    def service_battery(self) -> ServiceBattery:
        return self.services[ServiceBattery.IID] # type: ignore[no-any-return]

    # 故障告警
    def service_fault_alarm(self) -> ServiceFaultAlarm:
        return self.services[ServiceFaultAlarm.IID] # type: ignore[no-any-return]

    # 倒计时提醒
    def service_alarm_clock(self) -> ServiceAlarmClock:
        return self.services[ServiceAlarmClock.IID] # type: ignore[no-any-return]

