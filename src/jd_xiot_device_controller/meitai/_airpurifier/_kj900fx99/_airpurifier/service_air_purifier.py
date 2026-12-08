from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on1 import PropertyOn1
from .properties.property_mode import PropertyMode
from .properties.property_fan_level import PropertyFanLevel
from .properties.property_on4 import PropertyOn4
from .properties.property_child_lock import PropertyChildLock
from .properties.property_filter_life_level import PropertyFilterLifeLevel
from .properties.property_on8 import PropertyOn8
from .properties.property_on9 import PropertyOn9

# 空气净化器
class ServiceAirPurifier(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:air-purifier:00009000:meitai:kj900f-x99:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Air Purifier"
        self.description["zh-CN"] = "空气净化器"

        self.properties[PropertyOn1.IID] = PropertyOn1()
        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyFanLevel.IID] = PropertyFanLevel()
        self.properties[PropertyOn4.IID] = PropertyOn4()
        self.properties[PropertyChildLock.IID] = PropertyChildLock()
        self.properties[PropertyFilterLifeLevel.IID] = PropertyFilterLifeLevel()
        self.properties[PropertyOn8.IID] = PropertyOn8()
        self.properties[PropertyOn9.IID] = PropertyOn9()



    # 开关
    def property_on1(self) -> PropertyOn1:
        return self.properties[PropertyOn1.IID] # type: ignore[no-any-return]

    # 模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 风速
    def property_fan_level(self) -> PropertyFanLevel:
        return self.properties[PropertyFanLevel.IID] # type: ignore[no-any-return]

    # 消毒开关
    def property_on4(self) -> PropertyOn4:
        return self.properties[PropertyOn4.IID] # type: ignore[no-any-return]

    # 童锁
    def property_child_lock(self) -> PropertyChildLock:
        return self.properties[PropertyChildLock.IID] # type: ignore[no-any-return]

    # 滤网寿命
    def property_filter_life_level(self) -> PropertyFilterLifeLevel:
        return self.properties[PropertyFilterLifeLevel.IID] # type: ignore[no-any-return]

    # 光感开关
    def property_on8(self) -> PropertyOn8:
        return self.properties[PropertyOn8.IID] # type: ignore[no-any-return]

    # 智感开关
    def property_on9(self) -> PropertyOn9:
        return self.properties[PropertyOn9.IID] # type: ignore[no-any-return]



