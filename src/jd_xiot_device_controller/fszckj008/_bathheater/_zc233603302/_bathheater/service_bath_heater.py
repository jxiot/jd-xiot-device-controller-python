from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_standby import ActionStandby


from .properties.property_on1 import PropertyOn1
from .properties.property_on2 import PropertyOn2
from .properties.property_on3 import PropertyOn3
from .properties.property_on4 import PropertyOn4
from .properties.property_on5 import PropertyOn5
from .properties.property_on6 import PropertyOn6

# 浴霸
class ServiceBathHeater(ServiceController):
    IID: int = 1025
    TYPE: str = "urn:jd-spec:service:bath-heater:0001abcd:fszckj008:zc2336033-02:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Bath Heater"
        self.description["zh-CN"] = "浴霸"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyOn2.IID] = PropertyOn2()
        self.properties[PropertyOn3.IID] = PropertyOn3()
        self.properties[PropertyOn4.IID] = PropertyOn4()
        self.properties[PropertyOn5.IID] = PropertyOn5()
        self.properties[PropertyOn6.IID] = PropertyOn6()

        self.actions[ActionStandby.IID] = ActionStandby()


    # 强暖
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 弱暖
    def property_on2(self) -> PropertyOn2:
        return self.properties[PropertyOn2.IID] # type: ignore[no-any-return]

    # 吹风
    def property_on3(self) -> PropertyOn3:
        return self.properties[PropertyOn3.IID] # type: ignore[no-any-return]

    # 换气
    def property_on4(self) -> PropertyOn4:
        return self.properties[PropertyOn4.IID] # type: ignore[no-any-return]

    # 干燥
    def property_on5(self) -> PropertyOn5:
        return self.properties[PropertyOn5.IID] # type: ignore[no-any-return]

    # 智能浴
    def property_on6(self) -> PropertyOn6:
        return self.properties[PropertyOn6.IID] # type: ignore[no-any-return]


    # 待机
    def action_standby(self) -> ActionStandby:
        return self.actions[ActionStandby.IID] # type: ignore[no-any-return]


