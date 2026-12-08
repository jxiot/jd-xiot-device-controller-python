from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._deviceinformation.service_device_information import ServiceDeviceInformation
from ._speaker.service_speaker import ServiceSpeaker
from ._mcuinformation.service_mcu_information import ServiceMcuInformation
from ._wificonnectivity.service_wifi_connectivity import ServiceWifiConnectivity
from ._aicontrol.service_ai_control import ServiceAiControl
from ._remotecontrol.service_remote_control import ServiceRemoteControl
from ._otamanagement.service_ota_management import ServiceOtaManagement
from ._washingmachinebasic.service_washing_machine_basic import ServiceWashingMachineBasic
from ._drum1002.service_drum1002 import ServiceDrum1002
from ._drum1003.service_drum1003 import ServiceDrum1003

# AIoT智能洗衣机
@register_device
class DeviceXqgf170dhi(DeviceController):
    TYPE: str = "urn:jd-spec:device:washing-machine:0000a002:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "AIoT Smart Washing Machine"
        self.description["zh-CN"] = "AIoT智能洗衣机"

        self.services[ServiceDeviceInformation.IID] = ServiceDeviceInformation()
        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMcuInformation.IID] = ServiceMcuInformation()
        self.services[ServiceWifiConnectivity.IID] = ServiceWifiConnectivity()
        self.services[ServiceAiControl.IID] = ServiceAiControl()
        self.services[ServiceRemoteControl.IID] = ServiceRemoteControl()
        self.services[ServiceOtaManagement.IID] = ServiceOtaManagement()
        self.services[ServiceWashingMachineBasic.IID] = ServiceWashingMachineBasic()
        self.services[ServiceDrum1002.IID] = ServiceDrum1002()
        self.services[ServiceDrum1003.IID] = ServiceDrum1003()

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

    # AI控制
    def service_ai_control(self) -> ServiceAiControl:
        return self.services[ServiceAiControl.IID] # type: ignore[no-any-return]

    # 远程控制
    def service_remote_control(self) -> ServiceRemoteControl:
        return self.services[ServiceRemoteControl.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management(self) -> ServiceOtaManagement:
        return self.services[ServiceOtaManagement.IID] # type: ignore[no-any-return]

    # 洗衣机基本服务
    def service_washing_machine_basic(self) -> ServiceWashingMachineBasic:
        return self.services[ServiceWashingMachineBasic.IID] # type: ignore[no-any-return]

    # 上筒控制服务
    def service_drum1002(self) -> ServiceDrum1002:
        return self.services[ServiceDrum1002.IID] # type: ignore[no-any-return]

    # 下筒控制服务
    def service_drum1003(self) -> ServiceDrum1003:
        return self.services[ServiceDrum1003.IID] # type: ignore[no-any-return]

