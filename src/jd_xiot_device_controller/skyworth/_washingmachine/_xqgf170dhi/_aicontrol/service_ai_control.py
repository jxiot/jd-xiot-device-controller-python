from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_drum_stop import ActionDrumStop
from .actions.action_drum_start import ActionDrumStart
from .actions.action_drum_pause import ActionDrumPause
from .actions.action_drum_reservation import ActionDrumReservation


from .properties.property_wash_mode import PropertyWashMode
from .properties.property_temperature import PropertyTemperature
from .properties.property_rinse_count import PropertyRinseCount
from .properties.property_spin_speed import PropertySpinSpeed
from .properties.property_drying_mode import PropertyDryingMode
from .properties.property_sterilization import PropertySterilization
from .properties.property_intensive_wash import PropertyIntensiveWash
from .properties.property_reservation_time import PropertyReservationTime
from .properties.property_index import PropertyIndex
from .properties.property_air_mode import PropertyAirMode
from .properties.property_detergent_dispense import PropertyDetergentDispense
from .properties.property_detergent_level import PropertyDetergentLevel
from .properties.property_softener_dispense import PropertySoftenerDispense
from .properties.property_softener_level import PropertySoftenerLevel

# AI控制
class ServiceAiControl(ServiceController):
    IID: int = 131
    TYPE: str = "urn:jd-spec:service:ai-control:00007c03:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "AI Control"
        self.description["zh-CN"] = "AI控制"

        self.properties[PropertyWashMode.IID] = PropertyWashMode()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyRinseCount.IID] = PropertyRinseCount()
        self.properties[PropertySpinSpeed.IID] = PropertySpinSpeed()
        self.properties[PropertyDryingMode.IID] = PropertyDryingMode()
        self.properties[PropertySterilization.IID] = PropertySterilization()
        self.properties[PropertyIntensiveWash.IID] = PropertyIntensiveWash()
        self.properties[PropertyReservationTime.IID] = PropertyReservationTime()
        self.properties[PropertyIndex.IID] = PropertyIndex()
        self.properties[PropertyAirMode.IID] = PropertyAirMode()
        self.properties[PropertyDetergentDispense.IID] = PropertyDetergentDispense()
        self.properties[PropertyDetergentLevel.IID] = PropertyDetergentLevel()
        self.properties[PropertySoftenerDispense.IID] = PropertySoftenerDispense()
        self.properties[PropertySoftenerLevel.IID] = PropertySoftenerLevel()

        self.actions[ActionDrumStop.IID] = ActionDrumStop()
        self.actions[ActionDrumStart.IID] = ActionDrumStart()
        self.actions[ActionDrumPause.IID] = ActionDrumPause()
        self.actions[ActionDrumReservation.IID] = ActionDrumReservation()


    # 洗衣模式
    def property_wash_mode(self) -> PropertyWashMode:
        return self.properties[PropertyWashMode.IID] # type: ignore[no-any-return]

    # 设定温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 设定漂洗次数
    def property_rinse_count(self) -> PropertyRinseCount:
        return self.properties[PropertyRinseCount.IID] # type: ignore[no-any-return]

    # 设定脱水转速
    def property_spin_speed(self) -> PropertySpinSpeed:
        return self.properties[PropertySpinSpeed.IID] # type: ignore[no-any-return]

    # 烘干模式配置
    def property_drying_mode(self) -> PropertyDryingMode:
        return self.properties[PropertyDryingMode.IID] # type: ignore[no-any-return]

    # 除菌开关
    def property_sterilization(self) -> PropertySterilization:
        return self.properties[PropertySterilization.IID] # type: ignore[no-any-return]

    # 加强洗开关
    def property_intensive_wash(self) -> PropertyIntensiveWash:
        return self.properties[PropertyIntensiveWash.IID] # type: ignore[no-any-return]

    # 预约剩余时间
    def property_reservation_time(self) -> PropertyReservationTime:
        return self.properties[PropertyReservationTime.IID] # type: ignore[no-any-return]

    # 控制标识位
    def property_index(self) -> PropertyIndex:
        return self.properties[PropertyIndex.IID] # type: ignore[no-any-return]

    # 空气洗配置
    def property_air_mode(self) -> PropertyAirMode:
        return self.properties[PropertyAirMode.IID] # type: ignore[no-any-return]

    # 洗涤剂投放开关
    def property_detergent_dispense(self) -> PropertyDetergentDispense:
        return self.properties[PropertyDetergentDispense.IID] # type: ignore[no-any-return]

    # 洗涤剂投放档位
    def property_detergent_level(self) -> PropertyDetergentLevel:
        return self.properties[PropertyDetergentLevel.IID] # type: ignore[no-any-return]

    # 柔顺剂投放开关
    def property_softener_dispense(self) -> PropertySoftenerDispense:
        return self.properties[PropertySoftenerDispense.IID] # type: ignore[no-any-return]

    # 柔顺剂投放档位
    def property_softener_level(self) -> PropertySoftenerLevel:
        return self.properties[PropertySoftenerLevel.IID] # type: ignore[no-any-return]


    # 终止洗涤
    def action_drum_stop(self) -> ActionDrumStop:
        return self.actions[ActionDrumStop.IID] # type: ignore[no-any-return]

    # 开始洗涤
    def action_drum_start(self) -> ActionDrumStart:
        return self.actions[ActionDrumStart.IID] # type: ignore[no-any-return]

    # 暂停
    def action_drum_pause(self) -> ActionDrumPause:
        return self.actions[ActionDrumPause.IID] # type: ignore[no-any-return]

    # 预约
    def action_drum_reservation(self) -> ActionDrumReservation:
        return self.actions[ActionDrumReservation.IID] # type: ignore[no-any-return]


