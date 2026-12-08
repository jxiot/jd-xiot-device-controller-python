from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_stop import ActionStop
from .actions.action_big_flush import ActionBigFlush
from .actions.action_small_flush import ActionSmallFlush
from .actions.action_start_foam_shield import ActionStartFoamShield
from .actions.action_open_door5 import ActionOpenDoor5
from .actions.action_open_door6 import ActionOpenDoor6
from .actions.action_open_door7 import ActionOpenDoor7
from .actions.action_open_door8 import ActionOpenDoor8


from .properties.property_mode import PropertyMode
from .properties.property_wash_mode import PropertyWashMode
from .properties.property_on4 import PropertyOn4
from .properties.property_on5 import PropertyOn5
from .properties.property_water_temperature import PropertyWaterTemperature
from .properties.property_water_pressure import PropertyWaterPressure
from .properties.property_nozzle_position import PropertyNozzlePosition
from .properties.property_on9 import PropertyOn9
from .properties.property_dry_wind_speed import PropertyDryWindSpeed
from .properties.property_dry_wind_temperature import PropertyDryWindTemperature
from .properties.property_water_tank_status import PropertyWaterTankStatus
from .properties.property_foam_shield_status import PropertyFoamShieldStatus
from .properties.property_on14 import PropertyOn14
from .properties.property_on15 import PropertyOn15
from .properties.property_on16 import PropertyOn16
from .properties.property_on17 import PropertyOn17
from .properties.property_seating_status import PropertySeatingStatus
from .properties.property_seat_temperature import PropertySeatTemperature
from .properties.property_on20 import PropertyOn20
from .properties.property_on21 import PropertyOn21

# 马桶
class ServiceToiletMain(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:toilet-main:00000001:41192832:hdz309lb-max:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Toilet Main"
        self.description["zh-CN"] = "马桶"

        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyWashMode.IID] = PropertyWashMode()
        self.properties[PropertyOn4.IID] = PropertyOn4()
        self.properties[PropertyOn5.IID] = PropertyOn5()
        self.properties[PropertyWaterTemperature.IID] = PropertyWaterTemperature()
        self.properties[PropertyWaterPressure.IID] = PropertyWaterPressure()
        self.properties[PropertyNozzlePosition.IID] = PropertyNozzlePosition()
        self.properties[PropertyOn9.IID] = PropertyOn9()
        self.properties[PropertyDryWindSpeed.IID] = PropertyDryWindSpeed()
        self.properties[PropertyDryWindTemperature.IID] = PropertyDryWindTemperature()
        self.properties[PropertyWaterTankStatus.IID] = PropertyWaterTankStatus()
        self.properties[PropertyFoamShieldStatus.IID] = PropertyFoamShieldStatus()
        self.properties[PropertyOn14.IID] = PropertyOn14()
        self.properties[PropertyOn15.IID] = PropertyOn15()
        self.properties[PropertyOn16.IID] = PropertyOn16()
        self.properties[PropertyOn17.IID] = PropertyOn17()
        self.properties[PropertySeatingStatus.IID] = PropertySeatingStatus()
        self.properties[PropertySeatTemperature.IID] = PropertySeatTemperature()
        self.properties[PropertyOn20.IID] = PropertyOn20()
        self.properties[PropertyOn21.IID] = PropertyOn21()

        self.actions[ActionStop.IID] = ActionStop()
        self.actions[ActionBigFlush.IID] = ActionBigFlush()
        self.actions[ActionSmallFlush.IID] = ActionSmallFlush()
        self.actions[ActionStartFoamShield.IID] = ActionStartFoamShield()
        self.actions[ActionOpenDoor5.IID] = ActionOpenDoor5()
        self.actions[ActionOpenDoor6.IID] = ActionOpenDoor6()
        self.actions[ActionOpenDoor7.IID] = ActionOpenDoor7()
        self.actions[ActionOpenDoor8.IID] = ActionOpenDoor8()


    # 冲水状态
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 清洗状态
    def property_wash_mode(self) -> PropertyWashMode:
        return self.properties[PropertyWashMode.IID] # type: ignore[no-any-return]

    # 移动清洗开关
    def property_on4(self) -> PropertyOn4:
        return self.properties[PropertyOn4.IID] # type: ignore[no-any-return]

    # 按摩清洗开关
    def property_on5(self) -> PropertyOn5:
        return self.properties[PropertyOn5.IID] # type: ignore[no-any-return]

    # 水温
    def property_water_temperature(self) -> PropertyWaterTemperature:
        return self.properties[PropertyWaterTemperature.IID] # type: ignore[no-any-return]

    # 水压
    def property_water_pressure(self) -> PropertyWaterPressure:
        return self.properties[PropertyWaterPressure.IID] # type: ignore[no-any-return]

    # 喷杆
    def property_nozzle_position(self) -> PropertyNozzlePosition:
        return self.properties[PropertyNozzlePosition.IID] # type: ignore[no-any-return]

    # 烘干开关
    def property_on9(self) -> PropertyOn9:
        return self.properties[PropertyOn9.IID] # type: ignore[no-any-return]

    # 烘干风速
    def property_dry_wind_speed(self) -> PropertyDryWindSpeed:
        return self.properties[PropertyDryWindSpeed.IID] # type: ignore[no-any-return]

    # 风温
    def property_dry_wind_temperature(self) -> PropertyDryWindTemperature:
        return self.properties[PropertyDryWindTemperature.IID] # type: ignore[no-any-return]

    # 水箱状态
    def property_water_tank_status(self) -> PropertyWaterTankStatus:
        return self.properties[PropertyWaterTankStatus.IID] # type: ignore[no-any-return]

    # 泡沐盾状态
    def property_foam_shield_status(self) -> PropertyFoamShieldStatus:
        return self.properties[PropertyFoamShieldStatus.IID] # type: ignore[no-any-return]

    # 杀菌开关
    def property_on14(self) -> PropertyOn14:
        return self.properties[PropertyOn14.IID] # type: ignore[no-any-return]

    # 喷感自洁
    def property_on15(self) -> PropertyOn15:
        return self.properties[PropertyOn15.IID] # type: ignore[no-any-return]

    # 翻盖开关
    def property_on16(self) -> PropertyOn16:
        return self.properties[PropertyOn16.IID] # type: ignore[no-any-return]

    # 翻圈开关
    def property_on17(self) -> PropertyOn17:
        return self.properties[PropertyOn17.IID] # type: ignore[no-any-return]

    # 落座状态
    def property_seating_status(self) -> PropertySeatingStatus:
        return self.properties[PropertySeatingStatus.IID] # type: ignore[no-any-return]

    # 座温
    def property_seat_temperature(self) -> PropertySeatTemperature:
        return self.properties[PropertySeatTemperature.IID] # type: ignore[no-any-return]

    # 节能开关
    def property_on20(self) -> PropertyOn20:
        return self.properties[PropertyOn20.IID] # type: ignore[no-any-return]

    # 落座自动润壁开关
    def property_on21(self) -> PropertyOn21:
        return self.properties[PropertyOn21.IID] # type: ignore[no-any-return]


    # 停止
    def action_stop(self) -> ActionStop:
        return self.actions[ActionStop.IID] # type: ignore[no-any-return]

    # 大冲
    def action_big_flush(self) -> ActionBigFlush:
        return self.actions[ActionBigFlush.IID] # type: ignore[no-any-return]

    # 小冲
    def action_small_flush(self) -> ActionSmallFlush:
        return self.actions[ActionSmallFlush.IID] # type: ignore[no-any-return]

    # 泡沫盾启动
    def action_start_foam_shield(self) -> ActionStartFoamShield:
        return self.actions[ActionStartFoamShield.IID] # type: ignore[no-any-return]

    # 臀洗
    def action_open_door5(self) -> ActionOpenDoor5:
        return self.actions[ActionOpenDoor5.IID] # type: ignore[no-any-return]

    # 妇洗
    def action_open_door6(self) -> ActionOpenDoor6:
        return self.actions[ActionOpenDoor6.IID] # type: ignore[no-any-return]

    # 儿童清洗
    def action_open_door7(self) -> ActionOpenDoor7:
        return self.actions[ActionOpenDoor7.IID] # type: ignore[no-any-return]

    # 通便
    def action_open_door8(self) -> ActionOpenDoor8:
        return self.actions[ActionOpenDoor8.IID] # type: ignore[no-any-return]


