from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_full_flush import ActionFullFlush
from .actions.action_partial_flush import ActionPartialFlush
from .actions.action_buttock_wash import ActionButtockWash
from .actions.action_feminine_wash import ActionFeminineWash
from .actions.action_drying import ActionDrying
from .actions.action_stop import ActionStop
from .actions.action_massage_wash import ActionMassageWash
from .actions.action_nozzle_cleaning import ActionNozzleCleaning


from .properties.property_seat_temperature_gear import PropertySeatTemperatureGear
from .properties.property_on3 import PropertyOn3
from .properties.property_mute import PropertyMute
from .properties.property_on6 import PropertyOn6
from .properties.property_on8 import PropertyOn8
from .properties.property_seated_state import PropertySeatedState
from .properties.property_water_temperature_gear import PropertyWaterTemperatureGear
from .properties.property_wind_temperature_gear import PropertyWindTemperatureGear
from .properties.property_water_pressure_gear import PropertyWaterPressureGear
from .properties.property_location_gear import PropertyLocationGear
from .properties.property_eco import PropertyEco
from .properties.property_vacation_mode import PropertyVacationMode
from .properties.property_on17 import PropertyOn17

# 马桶
class ServiceToilet(ServiceController):
    IID: int = 1007
    TYPE: str = "urn:jd-spec:service:toilet:000007d6:hegii:jce723a-jd:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Toilet"
        self.description["zh-CN"] = "马桶"

        self.properties[PropertySeatTemperatureGear.IID] = PropertySeatTemperatureGear()
        self.properties[PropertyOn3.IID] = PropertyOn3()
        self.properties[PropertyMute.IID] = PropertyMute()
        self.properties[PropertyOn6.IID] = PropertyOn6()
        self.properties[PropertyOn8.IID] = PropertyOn8()
        self.properties[PropertySeatedState.IID] = PropertySeatedState()
        self.properties[PropertyWaterTemperatureGear.IID] = PropertyWaterTemperatureGear()
        self.properties[PropertyWindTemperatureGear.IID] = PropertyWindTemperatureGear()
        self.properties[PropertyWaterPressureGear.IID] = PropertyWaterPressureGear()
        self.properties[PropertyLocationGear.IID] = PropertyLocationGear()
        self.properties[PropertyEco.IID] = PropertyEco()
        self.properties[PropertyVacationMode.IID] = PropertyVacationMode()
        self.properties[PropertyOn17.IID] = PropertyOn17()

        self.actions[ActionFullFlush.IID] = ActionFullFlush()
        self.actions[ActionPartialFlush.IID] = ActionPartialFlush()
        self.actions[ActionButtockWash.IID] = ActionButtockWash()
        self.actions[ActionFeminineWash.IID] = ActionFeminineWash()
        self.actions[ActionDrying.IID] = ActionDrying()
        self.actions[ActionStop.IID] = ActionStop()
        self.actions[ActionMassageWash.IID] = ActionMassageWash()
        self.actions[ActionNozzleCleaning.IID] = ActionNozzleCleaning()


    # 座温档位
    def property_seat_temperature_gear(self) -> PropertySeatTemperatureGear:
        return self.properties[PropertySeatTemperatureGear.IID] # type: ignore[no-any-return]

    # 自动冲水
    def property_on3(self) -> PropertyOn3:
        return self.properties[PropertyOn3.IID] # type: ignore[no-any-return]

    # 静音
    def property_mute(self) -> PropertyMute:
        return self.properties[PropertyMute.IID] # type: ignore[no-any-return]

    # 夜灯开关
    def property_on6(self) -> PropertyOn6:
        return self.properties[PropertyOn6.IID] # type: ignore[no-any-return]

    # 脚感开关
    def property_on8(self) -> PropertyOn8:
        return self.properties[PropertyOn8.IID] # type: ignore[no-any-return]

    # 落座状态
    def property_seated_state(self) -> PropertySeatedState:
        return self.properties[PropertySeatedState.IID] # type: ignore[no-any-return]

    # 水温档位
    def property_water_temperature_gear(self) -> PropertyWaterTemperatureGear:
        return self.properties[PropertyWaterTemperatureGear.IID] # type: ignore[no-any-return]

    # 风温档位
    def property_wind_temperature_gear(self) -> PropertyWindTemperatureGear:
        return self.properties[PropertyWindTemperatureGear.IID] # type: ignore[no-any-return]

    # 水压档位
    def property_water_pressure_gear(self) -> PropertyWaterPressureGear:
        return self.properties[PropertyWaterPressureGear.IID] # type: ignore[no-any-return]

    # 位置档位
    def property_location_gear(self) -> PropertyLocationGear:
        return self.properties[PropertyLocationGear.IID] # type: ignore[no-any-return]

    # 节能
    def property_eco(self) -> PropertyEco:
        return self.properties[PropertyEco.IID] # type: ignore[no-any-return]

    # 度假模式
    def property_vacation_mode(self) -> PropertyVacationMode:
        return self.properties[PropertyVacationMode.IID] # type: ignore[no-any-return]

    # 自动清洗管路开关
    def property_on17(self) -> PropertyOn17:
        return self.properties[PropertyOn17.IID] # type: ignore[no-any-return]


    # 大冲
    def action_full_flush(self) -> ActionFullFlush:
        return self.actions[ActionFullFlush.IID] # type: ignore[no-any-return]

    # 小冲
    def action_partial_flush(self) -> ActionPartialFlush:
        return self.actions[ActionPartialFlush.IID] # type: ignore[no-any-return]

    # 臀洗
    def action_buttock_wash(self) -> ActionButtockWash:
        return self.actions[ActionButtockWash.IID] # type: ignore[no-any-return]

    # 妇洗
    def action_feminine_wash(self) -> ActionFeminineWash:
        return self.actions[ActionFeminineWash.IID] # type: ignore[no-any-return]

    # 烘干
    def action_drying(self) -> ActionDrying:
        return self.actions[ActionDrying.IID] # type: ignore[no-any-return]

    # 停止
    def action_stop(self) -> ActionStop:
        return self.actions[ActionStop.IID] # type: ignore[no-any-return]

    # 移动冲洗
    def action_massage_wash(self) -> ActionMassageWash:
        return self.actions[ActionMassageWash.IID] # type: ignore[no-any-return]

    # 喷头清洗
    def action_nozzle_cleaning(self) -> ActionNozzleCleaning:
        return self.actions[ActionNozzleCleaning.IID] # type: ignore[no-any-return]


