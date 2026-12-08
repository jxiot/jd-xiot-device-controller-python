from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_intermittent import PropertyIntermittent
from .properties.property_adjustable import PropertyAdjustable
from .properties.property_lid_open4 import PropertyLidOpen4
from .properties.property_lid_open5 import PropertyLidOpen5
from .properties.property_installed import PropertyInstalled
from .properties.property_on import PropertyOn

# 搅拌功能
class ServiceMixing(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:mixing:00000001:changdi:cd7002:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Mixing Function"
        self.description["zh-CN"] = "搅拌功能"

        self.properties[PropertyIntermittent.IID] = PropertyIntermittent()
        self.properties[PropertyAdjustable.IID] = PropertyAdjustable()
        self.properties[PropertyLidOpen4.IID] = PropertyLidOpen4()
        self.properties[PropertyLidOpen5.IID] = PropertyLidOpen5()
        self.properties[PropertyInstalled.IID] = PropertyInstalled()
        self.properties[PropertyOn.IID] = PropertyOn()



    # 是否间歇搅拌
    def property_intermittent(self) -> PropertyIntermittent:
        return self.properties[PropertyIntermittent.IID] # type: ignore[no-any-return]

    # 搅拌模式是否可调
    def property_adjustable(self) -> PropertyAdjustable:
        return self.properties[PropertyAdjustable.IID] # type: ignore[no-any-return]

    # 果汁杯开盖状态
    def property_lid_open4(self) -> PropertyLidOpen4:
        return self.properties[PropertyLidOpen4.IID] # type: ignore[no-any-return]

    # 碗盖状态
    def property_lid_open5(self) -> PropertyLidOpen5:
        return self.properties[PropertyLidOpen5.IID] # type: ignore[no-any-return]

    # 搅拌碗状态
    def property_installed(self) -> PropertyInstalled:
        return self.properties[PropertyInstalled.IID] # type: ignore[no-any-return]

    # 机身开关状态
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]



