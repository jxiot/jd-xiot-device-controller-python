from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.protocol import Protocol

# 模组信息
class ModuleInformation(ServiceController):
    IID: int = 128
    TYPE: str = "urn:jd-spec:service:module-information:00000c1e:jd:jdznxtd01sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Module Information"
        self.description["zh-CN"] = "模组信息"

        self.properties[Protocol.IID] = Protocol()



    # 通信方式
    def protocol_(self) -> Protocol:
        return self.properties[Protocol.IID] # type: ignore[no-any-return]



