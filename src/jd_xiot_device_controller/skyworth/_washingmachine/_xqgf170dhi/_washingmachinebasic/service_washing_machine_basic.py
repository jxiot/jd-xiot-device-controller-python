from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_comm_fault import PropertyCommFault
from .properties.property_buzzer import PropertyBuzzer
from .properties.property_detergent_status import PropertyDetergentStatus
from .properties.property_softener_status import PropertySoftenerStatus

# 洗衣机基本服务
class ServiceWashingMachineBasic(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:washing-machine-basic:00007c01:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Washing Machine Basic"
        self.description["zh-CN"] = "洗衣机基本服务"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyCommFault.IID] = PropertyCommFault()
        self.properties[PropertyBuzzer.IID] = PropertyBuzzer()
        self.properties[PropertyDetergentStatus.IID] = PropertyDetergentStatus()
        self.properties[PropertySoftenerStatus.IID] = PropertySoftenerStatus()



    # 总开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 通信故障
    def property_comm_fault(self) -> PropertyCommFault:
        return self.properties[PropertyCommFault.IID] # type: ignore[no-any-return]

    # 提示音开关
    def property_buzzer(self) -> PropertyBuzzer:
        return self.properties[PropertyBuzzer.IID] # type: ignore[no-any-return]

    # 洗涤剂状态
    def property_detergent_status(self) -> PropertyDetergentStatus:
        return self.properties[PropertyDetergentStatus.IID] # type: ignore[no-any-return]

    # 柔顺剂状态
    def property_softener_status(self) -> PropertySoftenerStatus:
        return self.properties[PropertySoftenerStatus.IID] # type: ignore[no-any-return]



