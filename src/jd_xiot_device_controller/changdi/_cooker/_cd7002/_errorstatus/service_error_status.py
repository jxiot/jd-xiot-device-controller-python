from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_error_status import PropertyErrorStatus

# 异常状态
class ServiceErrorStatus(ServiceController):
    IID: int = 1005
    TYPE: str = "urn:jd-spec:service:error-status:00000001:changdi:cd7002:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Error Status"
        self.description["zh-CN"] = "异常状态"

        self.properties[PropertyErrorStatus.IID] = PropertyErrorStatus()



    # 异常状态
    def property_error_status(self) -> PropertyErrorStatus:
        return self.properties[PropertyErrorStatus.IID] # type: ignore[no-any-return]



