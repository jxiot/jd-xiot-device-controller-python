from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.brightness1 import Brightness1
from .properties.brightness2 import Brightness2
from .properties.sleep_mode import SleepMode

# 指示灯
class IndicatorLight(ServiceController):
    IID: int = 4
    TYPE: str = "urn:jd-spec:service:indicator-light:000007d4:jd:jdzn3kg03lf:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Indicator Light"
        self.description["zh-CN"] = "指示灯"

        self.properties[Brightness1.IID] = Brightness1()
        self.properties[Brightness2.IID] = Brightness2()
        self.properties[SleepMode.IID] = SleepMode()



    # 高亮亮度
    def brightness1_(self) -> Brightness1:
        return self.properties[Brightness1.IID] # type: ignore[no-any-return]

    # 低亮亮度
    def brightness2_(self) -> Brightness2:
        return self.properties[Brightness2.IID] # type: ignore[no-any-return]

    # 睡眠模式
    def sleep_mode_(self) -> SleepMode:
        return self.properties[SleepMode.IID] # type: ignore[no-any-return]



