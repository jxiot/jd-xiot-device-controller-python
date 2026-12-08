from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_drum_stop import ActionDrumStop
from .actions.action_drum_start import ActionDrumStart
from .actions.action_drum_pause import ActionDrumPause
from .actions.action_drum_reservation import ActionDrumReservation

from .events.event_drum_finished import EventDrumFinished

from .properties.property_drum_status import PropertyDrumStatus
from .properties.property_drum_fault import PropertyDrumFault
from .properties.property_door_lock import PropertyDoorLock
from .properties.property_wash_mode import PropertyWashMode
from .properties.property_remaining_time import PropertyRemainingTime
from .properties.property_temperature import PropertyTemperature
from .properties.property_rinse_count import PropertyRinseCount
from .properties.property_spin_speed import PropertySpinSpeed
from .properties.property_drying_mode import PropertyDryingMode
from .properties.property_running_status import PropertyRunningStatus
from .properties.property_sterilization import PropertySterilization
from .properties.property_intensive_wash import PropertyIntensiveWash
from .properties.property_reservation_time import PropertyReservationTime
from .properties.property_wash_count import PropertyWashCount
from .properties.property_air_mode import PropertyAirMode
from .properties.property_detergent_dispense import PropertyDetergentDispense
from .properties.property_detergent_level import PropertyDetergentLevel
from .properties.property_softener_dispense import PropertySoftenerDispense
from .properties.property_softener_level import PropertySoftenerLevel

# 下筒控制服务
class ServiceDrum1003(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:drum:00007c03:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Lower Drum Control"
        self.description["zh-CN"] = "下筒控制服务"

        self.properties[PropertyDrumStatus.IID] = PropertyDrumStatus()
        self.properties[PropertyDrumFault.IID] = PropertyDrumFault()
        self.properties[PropertyDoorLock.IID] = PropertyDoorLock()
        self.properties[PropertyWashMode.IID] = PropertyWashMode()
        self.properties[PropertyRemainingTime.IID] = PropertyRemainingTime()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyRinseCount.IID] = PropertyRinseCount()
        self.properties[PropertySpinSpeed.IID] = PropertySpinSpeed()
        self.properties[PropertyDryingMode.IID] = PropertyDryingMode()
        self.properties[PropertyRunningStatus.IID] = PropertyRunningStatus()
        self.properties[PropertySterilization.IID] = PropertySterilization()
        self.properties[PropertyIntensiveWash.IID] = PropertyIntensiveWash()
        self.properties[PropertyReservationTime.IID] = PropertyReservationTime()
        self.properties[PropertyWashCount.IID] = PropertyWashCount()
        self.properties[PropertyAirMode.IID] = PropertyAirMode()
        self.properties[PropertyDetergentDispense.IID] = PropertyDetergentDispense()
        self.properties[PropertyDetergentLevel.IID] = PropertyDetergentLevel()
        self.properties[PropertySoftenerDispense.IID] = PropertySoftenerDispense()
        self.properties[PropertySoftenerLevel.IID] = PropertySoftenerLevel()

        self.actions[ActionDrumStop.IID] = ActionDrumStop()
        self.actions[ActionDrumStart.IID] = ActionDrumStart()
        self.actions[ActionDrumPause.IID] = ActionDrumPause()
        self.actions[ActionDrumReservation.IID] = ActionDrumReservation()

        self.events[EventDrumFinished.IID] = EventDrumFinished()

    # 下筒状态
    def property_drum_status(self) -> PropertyDrumStatus:
        return self.properties[PropertyDrumStatus.IID] # type: ignore[no-any-return]

    # 下筒故障类型
    def property_drum_fault(self) -> PropertyDrumFault:
        return self.properties[PropertyDrumFault.IID] # type: ignore[no-any-return]

    # 下筒门锁定状态
    def property_door_lock(self) -> PropertyDoorLock:
        return self.properties[PropertyDoorLock.IID] # type: ignore[no-any-return]

    # 下筒洗衣模式
    def property_wash_mode(self) -> PropertyWashMode:
        return self.properties[PropertyWashMode.IID] # type: ignore[no-any-return]

    # 下筒剩余时间
    def property_remaining_time(self) -> PropertyRemainingTime:
        return self.properties[PropertyRemainingTime.IID] # type: ignore[no-any-return]

    # 下筒设定温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 下筒设定漂洗次数
    def property_rinse_count(self) -> PropertyRinseCount:
        return self.properties[PropertyRinseCount.IID] # type: ignore[no-any-return]

    # 下筒设定脱水转速
    def property_spin_speed(self) -> PropertySpinSpeed:
        return self.properties[PropertySpinSpeed.IID] # type: ignore[no-any-return]

    # 下筒烘干模式配置
    def property_drying_mode(self) -> PropertyDryingMode:
        return self.properties[PropertyDryingMode.IID] # type: ignore[no-any-return]

    # 下筒运行状态
    def property_running_status(self) -> PropertyRunningStatus:
        return self.properties[PropertyRunningStatus.IID] # type: ignore[no-any-return]

    # 下筒除菌开关
    def property_sterilization(self) -> PropertySterilization:
        return self.properties[PropertySterilization.IID] # type: ignore[no-any-return]

    # 下筒加强洗开关
    def property_intensive_wash(self) -> PropertyIntensiveWash:
        return self.properties[PropertyIntensiveWash.IID] # type: ignore[no-any-return]

    # 下筒预约剩余时间
    def property_reservation_time(self) -> PropertyReservationTime:
        return self.properties[PropertyReservationTime.IID] # type: ignore[no-any-return]

    # 下筒已洗衣次数
    def property_wash_count(self) -> PropertyWashCount:
        return self.properties[PropertyWashCount.IID] # type: ignore[no-any-return]

    # 下筒空气洗配置
    def property_air_mode(self) -> PropertyAirMode:
        return self.properties[PropertyAirMode.IID] # type: ignore[no-any-return]

    # 洗涤剂下筒投放开关
    def property_detergent_dispense(self) -> PropertyDetergentDispense:
        return self.properties[PropertyDetergentDispense.IID] # type: ignore[no-any-return]

    # 洗涤剂下筒投放档位
    def property_detergent_level(self) -> PropertyDetergentLevel:
        return self.properties[PropertyDetergentLevel.IID] # type: ignore[no-any-return]

    # 柔顺剂下筒投放开关
    def property_softener_dispense(self) -> PropertySoftenerDispense:
        return self.properties[PropertySoftenerDispense.IID] # type: ignore[no-any-return]

    # 柔顺剂下筒投放档位
    def property_softener_level(self) -> PropertySoftenerLevel:
        return self.properties[PropertySoftenerLevel.IID] # type: ignore[no-any-return]


    # 下筒终止洗涤
    def action_drum_stop(self) -> ActionDrumStop:
        return self.actions[ActionDrumStop.IID] # type: ignore[no-any-return]

    # 下筒开始洗涤
    def action_drum_start(self) -> ActionDrumStart:
        return self.actions[ActionDrumStart.IID] # type: ignore[no-any-return]

    # 下筒暂停
    def action_drum_pause(self) -> ActionDrumPause:
        return self.actions[ActionDrumPause.IID] # type: ignore[no-any-return]

    # 下筒预约
    def action_drum_reservation(self) -> ActionDrumReservation:
        return self.actions[ActionDrumReservation.IID] # type: ignore[no-any-return]


    # 下筒洗衣结束
    def event_drum_finished(self) -> EventDrumFinished:
        return self.events[EventDrumFinished.IID] # type: ignore[no-any-return]

