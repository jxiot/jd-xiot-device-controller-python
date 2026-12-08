from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_lock import PropertyLock

# 调试
class ServiceDebug(ServiceController):
    IID: int = 136
    TYPE: str = "urn:jd-spec:service:debug:00000001:jd:jdznxtd02sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Debug"
        self.description["zh-CN"] = "调试"

        self.properties[PropertyLock.IID] = PropertyLock()



    # 调试锁
    def property_lock(self) -> PropertyLock:
        return self.properties[PropertyLock.IID] # type: ignore[no-any-return]



