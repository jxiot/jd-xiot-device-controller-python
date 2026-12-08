from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_fixed_duration_timer_set import PropertyFixedDurationTimerSet
from .properties.property_fixed_duration_timer_remaining import PropertyFixedDurationTimerRemaining

# 定时躺平
class ServiceFixedDurationTimer(ServiceController):
    IID: int = 1005
    TYPE: str = "urn:jd-spec:service:fixed-duration-timer:00007805:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Lie down regularly"
        self.description["zh-CN"] = "定时躺平"

        self.properties[PropertyFixedDurationTimerSet.IID] = PropertyFixedDurationTimerSet()
        self.properties[PropertyFixedDurationTimerRemaining.IID] = PropertyFixedDurationTimerRemaining()



    # 定时躺平时间
    def property_fixed_duration_timer_set(self) -> PropertyFixedDurationTimerSet:
        return self.properties[PropertyFixedDurationTimerSet.IID] # type: ignore[no-any-return]

    # 定时躺平剩余时间
    def property_fixed_duration_timer_remaining(self) -> PropertyFixedDurationTimerRemaining:
        return self.properties[PropertyFixedDurationTimerRemaining.IID] # type: ignore[no-any-return]



