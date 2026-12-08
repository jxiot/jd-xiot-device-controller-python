from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController


from .events.event_leak_fault import EventLeakFault

from .properties.property_protocol import PropertyProtocol

# 模组信息
class ServiceModuleInformation(ServiceController):
    IID: int = 128
    TYPE: str = "urn:jd-spec:service:module-information:00000c1e:jd:jdznsd03sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Module Information"
        self.description["zh-CN"] = "模组信息"

        self.properties[PropertyProtocol.IID] = PropertyProtocol()


        self.events[EventLeakFault.IID] = EventLeakFault()

    # 通信方式
    def property_protocol(self) -> PropertyProtocol:
        return self.properties[PropertyProtocol.IID] # type: ignore[no-any-return]



    # 漏水故障
    def event_leak_fault(self) -> EventLeakFault:
        return self.events[EventLeakFault.IID] # type: ignore[no-any-return]

