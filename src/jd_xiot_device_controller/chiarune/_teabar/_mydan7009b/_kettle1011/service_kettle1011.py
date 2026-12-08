from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_add_water import ActionAddWater
from .actions.action_stop_water import ActionStopWater

from .events.event_kettle_not_placed import EventKettleNotPlaced
from .events.event_kettle_overheat import EventKettleOverheat

from .properties.property_on import PropertyOn
from .properties.property_mode import PropertyMode
from .properties.property_target_temperature import PropertyTargetTemperature
from .properties.property_keep_warm import PropertyKeepWarm
from .properties.property_keep_warm_temperature import PropertyKeepWarmTemperature
from .properties.property_temperature import PropertyTemperature
from .properties.property_status import PropertyStatus
from .properties.property_fault import PropertyFault
from .properties.property_water_volume import PropertyWaterVolume
from .properties.property_status_code import PropertyStatusCode

# 右水壶
class ServiceKettle1011(ServiceController):
    IID: int = 1011
    TYPE: str = "urn:jd-spec:service:kettle:00007818:chiarune:my-dan7009b:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Right Kettle"
        self.description["zh-CN"] = "右水壶"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyTargetTemperature.IID] = PropertyTargetTemperature()
        self.properties[PropertyKeepWarm.IID] = PropertyKeepWarm()
        self.properties[PropertyKeepWarmTemperature.IID] = PropertyKeepWarmTemperature()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyStatus.IID] = PropertyStatus()
        self.properties[PropertyFault.IID] = PropertyFault()
        self.properties[PropertyWaterVolume.IID] = PropertyWaterVolume()
        self.properties[PropertyStatusCode.IID] = PropertyStatusCode()

        self.actions[ActionAddWater.IID] = ActionAddWater()
        self.actions[ActionStopWater.IID] = ActionStopWater()

        self.events[EventKettleNotPlaced.IID] = EventKettleNotPlaced()
        self.events[EventKettleOverheat.IID] = EventKettleOverheat()

    # 烧水开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 泡茶模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 烧水目标温度
    def property_target_temperature(self) -> PropertyTargetTemperature:
        return self.properties[PropertyTargetTemperature.IID] # type: ignore[no-any-return]

    # 恒温开关
    def property_keep_warm(self) -> PropertyKeepWarm:
        return self.properties[PropertyKeepWarm.IID] # type: ignore[no-any-return]

    # 恒温温度
    def property_keep_warm_temperature(self) -> PropertyKeepWarmTemperature:
        return self.properties[PropertyKeepWarmTemperature.IID] # type: ignore[no-any-return]

    # 水壶实时温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 水壶状态
    def property_status(self) -> PropertyStatus:
        return self.properties[PropertyStatus.IID] # type: ignore[no-any-return]

    # 水壶干烧故障
    def property_fault(self) -> PropertyFault:
        return self.properties[PropertyFault.IID] # type: ignore[no-any-return]

    # 加水量
    def property_water_volume(self) -> PropertyWaterVolume:
        return self.properties[PropertyWaterVolume.IID] # type: ignore[no-any-return]

    # 状态码
    def property_status_code(self) -> PropertyStatusCode:
        return self.properties[PropertyStatusCode.IID] # type: ignore[no-any-return]


    # 右加水
    def action_add_water(self) -> ActionAddWater:
        return self.actions[ActionAddWater.IID] # type: ignore[no-any-return]

    # 右停水
    def action_stop_water(self) -> ActionStopWater:
        return self.actions[ActionStopWater.IID] # type: ignore[no-any-return]


    # 烧水壶未放
    def event_kettle_not_placed(self) -> EventKettleNotPlaced:
        return self.events[EventKettleNotPlaced.IID] # type: ignore[no-any-return]

    # 烧水壶干烧
    def event_kettle_overheat(self) -> EventKettleOverheat:
        return self.events[EventKettleOverheat.IID] # type: ignore[no-any-return]

