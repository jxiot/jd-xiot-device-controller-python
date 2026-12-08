from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on1 import PropertyOn1
from .properties.property_on2 import PropertyOn2
from .properties.property_brightness3 import PropertyBrightness3
from .properties.property_mode import PropertyMode
from .properties.property_brightness11 import PropertyBrightness11

# 灯
class ServiceLight(ServiceController):
    IID: int = 1026
    TYPE: str = "urn:jd-spec:service:light:00000101:l001038640:ro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyOn2.IID] = PropertyOn2()
        self.properties[PropertyBrightness3.IID] = PropertyBrightness3()
        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyBrightness11.IID] = PropertyBrightness11()



    # 开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 照明开关
    def property_on2(self) -> PropertyOn2:
        return self.properties[PropertyOn2.IID] # type: ignore[no-any-return]

    # 照明亮度
    def property_brightness3(self) -> PropertyBrightness3:
        return self.properties[PropertyBrightness3.IID] # type: ignore[no-any-return]

    # 掌拍模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 语音亮度
    def property_brightness11(self) -> PropertyBrightness11:
        return self.properties[PropertyBrightness11.IID] # type: ignore[no-any-return]



