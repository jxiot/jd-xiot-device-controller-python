from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_fan_fault import PropertyFanFault
from .properties.property_sterilization_fault import PropertySterilizationFault
from .properties.property_cleaning_fault import PropertyCleaningFault

# 故障报警
class ServiceFaultAlarm(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:fault-alarm:00000002:shinva:space-y-d60-n1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fault Alarm"
        self.description["zh-CN"] = "故障报警"

        self.properties[PropertyFanFault.IID] = PropertyFanFault()
        self.properties[PropertySterilizationFault.IID] = PropertySterilizationFault()
        self.properties[PropertyCleaningFault.IID] = PropertyCleaningFault()



    # 风机故障
    def property_fan_fault(self) -> PropertyFanFault:
        return self.properties[PropertyFanFault.IID] # type: ignore[no-any-return]

    # 消毒故障
    def property_sterilization_fault(self) -> PropertySterilizationFault:
        return self.properties[PropertySterilizationFault.IID] # type: ignore[no-any-return]

    # 清洗故障
    def property_cleaning_fault(self) -> PropertyCleaningFault:
        return self.properties[PropertyCleaningFault.IID] # type: ignore[no-any-return]



