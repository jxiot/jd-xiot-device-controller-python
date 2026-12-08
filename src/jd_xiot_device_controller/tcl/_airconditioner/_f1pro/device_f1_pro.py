from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._speaker.service_speaker import ServiceSpeaker
from ._airconditioner.service_air_conditioner import ServiceAirConditioner
from ._timer.service_timer import ServiceTimer

# 空调
@register_device
class DeviceF1Pro(DeviceController):
    TYPE: str = "urn:jd-spec:device:air-conditioner:00000005:tcl:f1-pro:1"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "空调"
        self.description["zh-CN"] = "空调"

        self.services[ServiceSpeaker.IID] = ServiceSpeaker()
        self.services[ServiceAirConditioner.IID] = ServiceAirConditioner()
        self.services[ServiceTimer.IID] = ServiceTimer()

    # 扬声器
    def service_speaker(self) -> ServiceSpeaker:
        return self.services[ServiceSpeaker.IID] # type: ignore[no-any-return]

    # 空调
    def service_air_conditioner(self) -> ServiceAirConditioner:
        return self.services[ServiceAirConditioner.IID] # type: ignore[no-any-return]

    # 定时器
    def service_timer(self) -> ServiceTimer:
        return self.services[ServiceTimer.IID] # type: ignore[no-any-return]

