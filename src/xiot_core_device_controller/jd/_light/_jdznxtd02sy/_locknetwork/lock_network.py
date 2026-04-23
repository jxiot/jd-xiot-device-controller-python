from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.lock_time import LockTime

# 锁定配网
class LockNetwork(ServiceController):
    IID: int = 3
    TYPE: str = "urn:jd-spec:service:lock-network:00000daf:jd:jdznxtd02sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Lock Network"
        self.description["zh-CN"] = "锁定配网"

        self.properties[LockTime.IID] = LockTime()



    # 锁定时长
    def lock_time_(self) -> LockTime:
        return self.properties[LockTime.IID] # type: ignore[no-any-return]



