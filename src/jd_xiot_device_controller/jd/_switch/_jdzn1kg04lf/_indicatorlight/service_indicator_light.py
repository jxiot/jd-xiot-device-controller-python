from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_brightness1 import PropertyBrightness1
from .properties.property_brightness2 import PropertyBrightness2
from .properties.property_sleep_mode import PropertySleepMode

# 指示灯
class ServiceIndicatorLight(ServiceController):
    IID: int = 4
    TYPE: str = "urn:jd-spec:service:indicator-light:000007d4:jd:jdzn1kg04lf:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Indicator Light"
        self.description["zh-CN"] = "指示灯"

        self.properties[PropertyBrightness1.IID] = PropertyBrightness1()
        self.properties[PropertyBrightness2.IID] = PropertyBrightness2()
        self.properties[PropertySleepMode.IID] = PropertySleepMode()



    # 高亮亮度
    def property_brightness1(self) -> PropertyBrightness1:
        return self.properties[PropertyBrightness1.IID] # type: ignore[no-any-return]

    # 低亮亮度
    def property_brightness2(self) -> PropertyBrightness2:
        return self.properties[PropertyBrightness2.IID] # type: ignore[no-any-return]

    # 睡眠模式
    def property_sleep_mode(self) -> PropertySleepMode:
        return self.properties[PropertySleepMode.IID] # type: ignore[no-any-return]



