from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on1 import PropertyOn1
from .properties.property_brightness import PropertyBrightness
from .properties.property_mode import PropertyMode
from .properties.property_on4 import PropertyOn4
from .properties.property_on5 import PropertyOn5

# 灯
class ServiceLight(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:light:000007df:pmfbj:hhlt0706:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyBrightness.IID] = PropertyBrightness()
        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyOn4.IID] = PropertyOn4()
        self.properties[PropertyOn5.IID] = PropertyOn5()



    # 开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 亮度
    def property_brightness(self) -> PropertyBrightness:
        return self.properties[PropertyBrightness.IID] # type: ignore[no-any-return]

    # 照明模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 自动调光开关
    def property_on4(self) -> PropertyOn4:
        return self.properties[PropertyOn4.IID] # type: ignore[no-any-return]

    # 入座感应开关
    def property_on5(self) -> PropertyOn5:
        return self.properties[PropertyOn5.IID] # type: ignore[no-any-return]



