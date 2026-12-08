from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_lock_time import PropertyLockTime

# 锁定配网
class ServiceLockNetwork(ServiceController):
    IID: int = 3
    TYPE: str = "urn:jd-spec:service:lock-network:00000daf:jd:jdznxtd01sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Lock Network"
        self.description["zh-CN"] = "锁定配网"

        self.properties[PropertyLockTime.IID] = PropertyLockTime()



    # 锁定时长
    def property_lock_time(self) -> PropertyLockTime:
        return self.properties[PropertyLockTime.IID] # type: ignore[no-any-return]



