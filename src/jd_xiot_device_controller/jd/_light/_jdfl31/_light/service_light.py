from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on1 import PropertyOn1
from .properties.property_on3 import PropertyOn3
from .properties.property_brightness4 import PropertyBrightness4
from .properties.property_on5 import PropertyOn5
from .properties.property_brightness6 import PropertyBrightness6
from .properties.property_seating_sensor_mode import PropertySeatingSensorMode
from .properties.property_mode import PropertyMode
from .properties.property_brightness10 import PropertyBrightness10

# 灯
class ServiceLight(ServiceController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:service:light:000007df:jd:jd-fl31:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyOn3.IID] = PropertyOn3()
        self.properties[PropertyBrightness4.IID] = PropertyBrightness4()
        self.properties[PropertyOn5.IID] = PropertyOn5()
        self.properties[PropertyBrightness6.IID] = PropertyBrightness6()
        self.properties[PropertySeatingSensorMode.IID] = PropertySeatingSensorMode()
        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyBrightness10.IID] = PropertyBrightness10()



    # 开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 上灯开关
    def property_on3(self) -> PropertyOn3:
        return self.properties[PropertyOn3.IID] # type: ignore[no-any-return]

    # 上灯亮度
    def property_brightness4(self) -> PropertyBrightness4:
        return self.properties[PropertyBrightness4.IID] # type: ignore[no-any-return]

    # 下灯开关
    def property_on5(self) -> PropertyOn5:
        return self.properties[PropertyOn5.IID] # type: ignore[no-any-return]

    # 下灯亮度
    def property_brightness6(self) -> PropertyBrightness6:
        return self.properties[PropertyBrightness6.IID] # type: ignore[no-any-return]

    # 入座感应开关
    def property_seating_sensor_mode(self) -> PropertySeatingSensorMode:
        return self.properties[PropertySeatingSensorMode.IID] # type: ignore[no-any-return]

    # 模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 亮度
    def property_brightness10(self) -> PropertyBrightness10:
        return self.properties[PropertyBrightness10.IID] # type: ignore[no-any-return]



