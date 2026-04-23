from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.lock import Lock

# 调试
class Debug(ServiceController):
    IID: int = 136
    TYPE: str = "urn:jd-spec:service:debug:00000001:jd:jdznxtd01sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Debug"
        self.description["zh-CN"] = "调试"

        self.properties[Lock.IID] = Lock()



    # 调试锁
    def lock_(self) -> Lock:
        return self.properties[Lock.IID] # type: ignore[no-any-return]



