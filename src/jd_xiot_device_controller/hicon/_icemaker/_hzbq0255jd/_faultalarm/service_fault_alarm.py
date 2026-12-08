from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_motor_operation_fault import PropertyMotorOperationFault
from .properties.property_refrigeration_fault import PropertyRefrigerationFault
from .properties.property_freezing_fault import PropertyFreezingFault
from .properties.property_communication_fault import PropertyCommunicationFault

# 故障告警
class ServiceFaultAlarm(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:fault-alarm:00000013:hicon:hzbq-0255-jd:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fault Alarm"
        self.description["zh-CN"] = "故障告警"

        self.properties[PropertyMotorOperationFault.IID] = PropertyMotorOperationFault()
        self.properties[PropertyRefrigerationFault.IID] = PropertyRefrigerationFault()
        self.properties[PropertyFreezingFault.IID] = PropertyFreezingFault()
        self.properties[PropertyCommunicationFault.IID] = PropertyCommunicationFault()



    # 电机运行故障
    def property_motor_operation_fault(self) -> PropertyMotorOperationFault:
        return self.properties[PropertyMotorOperationFault.IID] # type: ignore[no-any-return]

    # 制冷故障
    def property_refrigeration_fault(self) -> PropertyRefrigerationFault:
        return self.properties[PropertyRefrigerationFault.IID] # type: ignore[no-any-return]

    # 冻结故障
    def property_freezing_fault(self) -> PropertyFreezingFault:
        return self.properties[PropertyFreezingFault.IID] # type: ignore[no-any-return]

    # 通讯故障
    def property_communication_fault(self) -> PropertyCommunicationFault:
        return self.properties[PropertyCommunicationFault.IID] # type: ignore[no-any-return]



