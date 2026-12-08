from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_fault_code import PropertyFaultCode

# 故障告警
class ServiceFaultAlarm(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:fault-alarm:00000002:zssjwsm:in4905whr:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fault Alarm"
        self.description["zh-CN"] = "故障告警"

        self.properties[PropertyFaultCode.IID] = PropertyFaultCode()



    # 故障代码
    def property_fault_code(self) -> PropertyFaultCode:
        return self.properties[PropertyFaultCode.IID] # type: ignore[no-any-return]



