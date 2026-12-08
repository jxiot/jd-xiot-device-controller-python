from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn
from .properties.property_fan_level import PropertyFanLevel
from .properties.property_vertical_swing import PropertyVerticalSwing
from .properties.property_horizontal_swing import PropertyHorizontalSwing
from .properties.property_mode import PropertyMode
from .properties.property_ion_purifier import PropertyIonPurifier
from .properties.property_off_timer import PropertyOffTimer

# 风扇
class ServiceFan(ServiceController):
    IID: int = 1025
    TYPE: str = "urn:jd-spec:service:fan:0000000e:uascent:20176:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fan"
        self.description["zh-CN"] = "风扇"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyFanLevel.IID] = PropertyFanLevel()
        self.properties[PropertyVerticalSwing.IID] = PropertyVerticalSwing()
        self.properties[PropertyHorizontalSwing.IID] = PropertyHorizontalSwing()
        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyIonPurifier.IID] = PropertyIonPurifier()
        self.properties[PropertyOffTimer.IID] = PropertyOffTimer()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 风速
    def property_fan_level(self) -> PropertyFanLevel:
        return self.properties[PropertyFanLevel.IID] # type: ignore[no-any-return]

    # 上下扫风
    def property_vertical_swing(self) -> PropertyVerticalSwing:
        return self.properties[PropertyVerticalSwing.IID] # type: ignore[no-any-return]

    # 左右扫风
    def property_horizontal_swing(self) -> PropertyHorizontalSwing:
        return self.properties[PropertyHorizontalSwing.IID] # type: ignore[no-any-return]

    # 模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 离子净化
    def property_ion_purifier(self) -> PropertyIonPurifier:
        return self.properties[PropertyIonPurifier.IID] # type: ignore[no-any-return]

    # 定时关机
    def property_off_timer(self) -> PropertyOffTimer:
        return self.properties[PropertyOffTimer.IID] # type: ignore[no-any-return]



