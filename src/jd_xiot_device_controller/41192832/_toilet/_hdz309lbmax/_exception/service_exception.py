from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController


from .events.event_alarm_type import EventAlarmType

from .properties.property_exception_info import PropertyExceptionInfo

# 异常
class ServiceException(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:exception:00000002:41192832:hdz309lb-max:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Exception"
        self.description["zh-CN"] = "异常"

        self.properties[PropertyExceptionInfo.IID] = PropertyExceptionInfo()


        self.events[EventAlarmType.IID] = EventAlarmType()

    # 异常信息
    def property_exception_info(self) -> PropertyExceptionInfo:
        return self.properties[PropertyExceptionInfo.IID] # type: ignore[no-any-return]



    # 报警类型
    def event_alarm_type(self) -> EventAlarmType:
        return self.events[EventAlarmType.IID] # type: ignore[no-any-return]

