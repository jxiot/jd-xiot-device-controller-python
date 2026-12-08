from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_fault import PropertyFault
from .properties.property_self_cleaning import PropertySelfCleaning
from .properties.property_self_cleaning_remind import PropertySelfCleaningRemind

# 烟机
class ServiceHood(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:hood:0000782b:vatti:cxw-200-j6058:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Hood"
        self.description["zh-CN"] = "烟机"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyFault.IID] = PropertyFault()
        self.properties[PropertySelfCleaning.IID] = PropertySelfCleaning()
        self.properties[PropertySelfCleaningRemind.IID] = PropertySelfCleaningRemind()



    # 总开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 错误码
    def property_fault(self) -> PropertyFault:
        return self.properties[PropertyFault.IID] # type: ignore[no-any-return]

    # 自清洁
    def property_self_cleaning(self) -> PropertySelfCleaning:
        return self.properties[PropertySelfCleaning.IID] # type: ignore[no-any-return]

    # 自清洁提醒
    def property_self_cleaning_remind(self) -> PropertySelfCleaningRemind:
        return self.properties[PropertySelfCleaningRemind.IID] # type: ignore[no-any-return]



