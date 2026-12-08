from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_exception import PropertyException

# 异常报警
class ServiceAlarm(ServiceController):
    IID: int = 1005
    TYPE: str = "urn:jd-spec:service:alarm:00000002:haers:hdm_450_16_debug:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Alarm"
        self.description["zh-CN"] = "异常报警"

        self.properties[PropertyException.IID] = PropertyException()



    # 异常
    def property_exception(self) -> PropertyException:
        return self.properties[PropertyException.IID] # type: ignore[no-any-return]



