from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_fault_status import PropertyFaultStatus

# 异常报警
class ServiceFaultAlarm(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:fault-alarm:00000002:yijian:jd001ultra_ai:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fault Alarm"
        self.description["zh-CN"] = "异常报警"

        self.properties[PropertyFaultStatus.IID] = PropertyFaultStatus()



    # 故障状态
    def property_fault_status(self) -> PropertyFaultStatus:
        return self.properties[PropertyFaultStatus.IID] # type: ignore[no-any-return]



