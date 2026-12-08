from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._speaker.service_speaker import ServiceSpeaker
from ._maincontrol.service_main_control import ServiceMainControl

# 智能洗衣机
@register_device
class DeviceJzxy1s(DeviceController):
    TYPE: str = "urn:jd-spec:device:washing-machine:00000001:tcl:jzxy1s:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Washing Machine"
        self.description["zh-CN"] = "智能洗衣机"

        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceMainControl.IID] = ServiceMainControl()

    # 扬声器
    def service_speaker(self) -> ServiceSpeaker:
        return self.services[ServiceSpeaker.IID] # type: ignore[no-any-return]

    # 洗衣机基本服务
    def service_main_control(self) -> ServiceMainControl:
        return self.services[ServiceMainControl.IID] # type: ignore[no-any-return]

