from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_alarm_time import PropertyAlarmTime
from .properties.property_alarm_on import PropertyAlarmOn

# 倒计时提醒
class ServiceAlarmClock(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:jd-spec:service:alarm-clock:00000003:zssjwsm:in4905whr:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Alarm Clock"
        self.description["zh-CN"] = "倒计时提醒"

        self.properties[PropertyAlarmTime.IID] = PropertyAlarmTime()
        self.properties[PropertyAlarmOn.IID] = PropertyAlarmOn()



    # 倒计时设置
    def property_alarm_time(self) -> PropertyAlarmTime:
        return self.properties[PropertyAlarmTime.IID] # type: ignore[no-any-return]

    # 倒计时开关
    def property_alarm_on(self) -> PropertyAlarmOn:
        return self.properties[PropertyAlarmOn.IID] # type: ignore[no-any-return]



