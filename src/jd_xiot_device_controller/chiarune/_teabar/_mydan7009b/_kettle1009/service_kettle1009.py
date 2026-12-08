from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_add_water import ActionAddWater
from .actions.action_stop_water import ActionStopWater


from .properties.property_keep_warm import PropertyKeepWarm
from .properties.property_keep_warm_start_time import PropertyKeepWarmStartTime
from .properties.property_keep_warm_duration import PropertyKeepWarmDuration
from .properties.property_water_volume import PropertyWaterVolume
from .properties.property_status_code import PropertyStatusCode

# 左水壶
class ServiceKettle1009(ServiceController):
    IID: int = 1009
    TYPE: str = "urn:jd-spec:service:kettle:00007819:chiarune:my-dan7009b:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Left Kettle"
        self.description["zh-CN"] = "左水壶"

        self.properties[PropertyKeepWarm.IID] = PropertyKeepWarm()
        self.properties[PropertyKeepWarmStartTime.IID] = PropertyKeepWarmStartTime()
        self.properties[PropertyKeepWarmDuration.IID] = PropertyKeepWarmDuration()
        self.properties[PropertyWaterVolume.IID] = PropertyWaterVolume()
        self.properties[PropertyStatusCode.IID] = PropertyStatusCode()

        self.actions[ActionAddWater.IID] = ActionAddWater()
        self.actions[ActionStopWater.IID] = ActionStopWater()


    # 保温开关
    def property_keep_warm(self) -> PropertyKeepWarm:
        return self.properties[PropertyKeepWarm.IID] # type: ignore[no-any-return]

    # 保温开启时间
    def property_keep_warm_start_time(self) -> PropertyKeepWarmStartTime:
        return self.properties[PropertyKeepWarmStartTime.IID] # type: ignore[no-any-return]

    # 保温时间配置
    def property_keep_warm_duration(self) -> PropertyKeepWarmDuration:
        return self.properties[PropertyKeepWarmDuration.IID] # type: ignore[no-any-return]

    # 加水量
    def property_water_volume(self) -> PropertyWaterVolume:
        return self.properties[PropertyWaterVolume.IID] # type: ignore[no-any-return]

    # 状态码
    def property_status_code(self) -> PropertyStatusCode:
        return self.properties[PropertyStatusCode.IID] # type: ignore[no-any-return]


    # 左加水
    def action_add_water(self) -> ActionAddWater:
        return self.actions[ActionAddWater.IID] # type: ignore[no-any-return]

    # 左停水
    def action_stop_water(self) -> ActionStopWater:
        return self.actions[ActionStopWater.IID] # type: ignore[no-any-return]


