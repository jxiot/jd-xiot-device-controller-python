from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_work_state import PropertyWorkState
from .properties.property_target_water_temperature import PropertyTargetWaterTemperature
from .properties.property_current_water_temperature import PropertyCurrentWaterTemperature
from .properties.property_drain_cold_water_outlet import PropertyDrainColdWaterOutlet
from .properties.property_on6 import PropertyOn6
from .properties.property_drain_cold_water_temperature import PropertyDrainColdWaterTemperature
from .properties.property_on9 import PropertyOn9
from .properties.property_on10 import PropertyOn10
from .properties.property_on11 import PropertyOn11
from .properties.property_on12 import PropertyOn12
from .properties.property_on13 import PropertyOn13

# 淋浴花洒
class ServiceShower(ServiceController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:service:shower:000007d6:canpro:sh3xc-02n:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Shower Head"
        self.description["zh-CN"] = "淋浴花洒"

        self.properties[PropertyWorkState.IID] = PropertyWorkState()
        self.properties[PropertyTargetWaterTemperature.IID] = PropertyTargetWaterTemperature()
        self.properties[PropertyCurrentWaterTemperature.IID] = PropertyCurrentWaterTemperature()
        self.properties[PropertyDrainColdWaterOutlet.IID] = PropertyDrainColdWaterOutlet()
        self.properties[PropertyOn6.IID] = PropertyOn6()
        self.properties[PropertyDrainColdWaterTemperature.IID] = PropertyDrainColdWaterTemperature()
        self.properties[PropertyOn9.IID] = PropertyOn9()
        self.properties[PropertyOn10.IID] = PropertyOn10()
        self.properties[PropertyOn11.IID] = PropertyOn11()
        self.properties[PropertyOn12.IID] = PropertyOn12()
        self.properties[PropertyOn13.IID] = PropertyOn13()



    # 工作状态
    def property_work_state(self) -> PropertyWorkState:
        return self.properties[PropertyWorkState.IID] # type: ignore[no-any-return]

    # 目标出水温度
    def property_target_water_temperature(self) -> PropertyTargetWaterTemperature:
        return self.properties[PropertyTargetWaterTemperature.IID] # type: ignore[no-any-return]

    # 当前水温温度
    def property_current_water_temperature(self) -> PropertyCurrentWaterTemperature:
        return self.properties[PropertyCurrentWaterTemperature.IID] # type: ignore[no-any-return]

    # 预排冷水出口
    def property_drain_cold_water_outlet(self) -> PropertyDrainColdWaterOutlet:
        return self.properties[PropertyDrainColdWaterOutlet.IID] # type: ignore[no-any-return]

    # 预排冷水开关
    def property_on6(self) -> PropertyOn6:
        return self.properties[PropertyOn6.IID] # type: ignore[no-any-return]

    # 预排冷水温度
    def property_drain_cold_water_temperature(self) -> PropertyDrainColdWaterTemperature:
        return self.properties[PropertyDrainColdWaterTemperature.IID] # type: ignore[no-any-return]

    # 冷水开关
    def property_on9(self) -> PropertyOn9:
        return self.properties[PropertyOn9.IID] # type: ignore[no-any-return]

    # 提示音
    def property_on10(self) -> PropertyOn10:
        return self.properties[PropertyOn10.IID] # type: ignore[no-any-return]

    # 手持花洒开关
    def property_on11(self) -> PropertyOn11:
        return self.properties[PropertyOn11.IID] # type: ignore[no-any-return]

    # 顶喷开关
    def property_on12(self) -> PropertyOn12:
        return self.properties[PropertyOn12.IID] # type: ignore[no-any-return]

    # 下出水开关
    def property_on13(self) -> PropertyOn13:
        return self.properties[PropertyOn13.IID] # type: ignore[no-any-return]



