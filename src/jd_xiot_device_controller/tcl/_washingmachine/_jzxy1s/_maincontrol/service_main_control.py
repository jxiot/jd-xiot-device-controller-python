from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_open_door import ActionOpenDoor


from .properties.property_power import PropertyPower
from .properties.property_wash_mode import PropertyWashMode
from .properties.property_temperature import PropertyTemperature
from .properties.property_rinse_count import PropertyRinseCount
from .properties.property_spin_speed import PropertySpinSpeed
from .properties.property_motor_mode import PropertyMotorMode
from .properties.property_dry_level import PropertyDryLevel
from .properties.property_dry_duration import PropertyDryDuration
from .properties.property_anti_wrinkle_duration import PropertyAntiWrinkleDuration
from .properties.property_anti_wrinkle_switch import PropertyAntiWrinkleSwitch
from .properties.property_stain_wash_switch import PropertyStainWashSwitch
from .properties.property_stain_wash_mode import PropertyStainWashMode
from .properties.property_drum_clean_reminder import PropertyDrumCleanReminder
from .properties.property_dynamic_rinse_switch import PropertyDynamicRinseSwitch
from .properties.property_soak_switch import PropertySoakSwitch
from .properties.property_reserved_finish_time import PropertyReservedFinishTime
from .properties.property_detergent_dispense_level import PropertyDetergentDispenseLevel
from .properties.property_softener_dispense_level import PropertySoftenerDispenseLevel
from .properties.property_brightness import PropertyBrightness
from .properties.property_wash_run_control import PropertyWashRunControl
from .properties.property_motor_run_mode import PropertyMotorRunMode
from .properties.property_on26 import PropertyOn26
from .properties.property_on27 import PropertyOn27
from .properties.property_on28 import PropertyOn28
from .properties.property_on29 import PropertyOn29
from .properties.property_on30 import PropertyOn30

# 洗衣机基本服务
class ServiceMainControl(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:main-control:00000001:tcl:jzxy1s:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Main Control"
        self.description["zh-CN"] = "洗衣机基本服务"

        self.properties[PropertyPower.IID] = PropertyPower()
        self.properties[PropertyWashMode.IID] = PropertyWashMode()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyRinseCount.IID] = PropertyRinseCount()
        self.properties[PropertySpinSpeed.IID] = PropertySpinSpeed()
        self.properties[PropertyMotorMode.IID] = PropertyMotorMode()
        self.properties[PropertyDryLevel.IID] = PropertyDryLevel()
        self.properties[PropertyDryDuration.IID] = PropertyDryDuration()
        self.properties[PropertyAntiWrinkleDuration.IID] = PropertyAntiWrinkleDuration()
        self.properties[PropertyAntiWrinkleSwitch.IID] = PropertyAntiWrinkleSwitch()
        self.properties[PropertyStainWashSwitch.IID] = PropertyStainWashSwitch()
        self.properties[PropertyStainWashMode.IID] = PropertyStainWashMode()
        self.properties[PropertyDrumCleanReminder.IID] = PropertyDrumCleanReminder()
        self.properties[PropertyDynamicRinseSwitch.IID] = PropertyDynamicRinseSwitch()
        self.properties[PropertySoakSwitch.IID] = PropertySoakSwitch()
        self.properties[PropertyReservedFinishTime.IID] = PropertyReservedFinishTime()
        self.properties[PropertyDetergentDispenseLevel.IID] = PropertyDetergentDispenseLevel()
        self.properties[PropertySoftenerDispenseLevel.IID] = PropertySoftenerDispenseLevel()
        self.properties[PropertyBrightness.IID] = PropertyBrightness()
        self.properties[PropertyWashRunControl.IID] = PropertyWashRunControl()
        self.properties[PropertyMotorRunMode.IID] = PropertyMotorRunMode()
        self.properties[PropertyOn26.IID] = PropertyOn26()
        self.properties[PropertyOn27.IID] = PropertyOn27()
        self.properties[PropertyOn28.IID] = PropertyOn28()
        self.properties[PropertyOn29.IID] = PropertyOn29()
        self.properties[PropertyOn30.IID] = PropertyOn30()

        self.actions[ActionOpenDoor.IID] = ActionOpenDoor()


    # 电源开关
    def property_power(self) -> PropertyPower:
        return self.properties[PropertyPower.IID] # type: ignore[no-any-return]

    # 洗涤模式
    def property_wash_mode(self) -> PropertyWashMode:
        return self.properties[PropertyWashMode.IID] # type: ignore[no-any-return]

    # 洗涤温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 漂洗次数
    def property_rinse_count(self) -> PropertyRinseCount:
        return self.properties[PropertyRinseCount.IID] # type: ignore[no-any-return]

    # 脱水转速
    def property_spin_speed(self) -> PropertySpinSpeed:
        return self.properties[PropertySpinSpeed.IID] # type: ignore[no-any-return]

    # 电机模式
    def property_motor_mode(self) -> PropertyMotorMode:
        return self.properties[PropertyMotorMode.IID] # type: ignore[no-any-return]

    # 烘干程度
    def property_dry_level(self) -> PropertyDryLevel:
        return self.properties[PropertyDryLevel.IID] # type: ignore[no-any-return]

    # 烘干时长
    def property_dry_duration(self) -> PropertyDryDuration:
        return self.properties[PropertyDryDuration.IID] # type: ignore[no-any-return]

    # 抗皱清新时长
    def property_anti_wrinkle_duration(self) -> PropertyAntiWrinkleDuration:
        return self.properties[PropertyAntiWrinkleDuration.IID] # type: ignore[no-any-return]

    # 清新开关
    def property_anti_wrinkle_switch(self) -> PropertyAntiWrinkleSwitch:
        return self.properties[PropertyAntiWrinkleSwitch.IID] # type: ignore[no-any-return]

    # 特渍洗开关
    def property_stain_wash_switch(self) -> PropertyStainWashSwitch:
        return self.properties[PropertyStainWashSwitch.IID] # type: ignore[no-any-return]

    # 特渍洗模式
    def property_stain_wash_mode(self) -> PropertyStainWashMode:
        return self.properties[PropertyStainWashMode.IID] # type: ignore[no-any-return]

    # 筒洗烘提醒开关
    def property_drum_clean_reminder(self) -> PropertyDrumCleanReminder:
        return self.properties[PropertyDrumCleanReminder.IID] # type: ignore[no-any-return]

    # 活水漂洗开关
    def property_dynamic_rinse_switch(self) -> PropertyDynamicRinseSwitch:
        return self.properties[PropertyDynamicRinseSwitch.IID] # type: ignore[no-any-return]

    # 浸泡开关
    def property_soak_switch(self) -> PropertySoakSwitch:
        return self.properties[PropertySoakSwitch.IID] # type: ignore[no-any-return]

    # 预约洗涤完成时间
    def property_reserved_finish_time(self) -> PropertyReservedFinishTime:
        return self.properties[PropertyReservedFinishTime.IID] # type: ignore[no-any-return]

    # 洗涤剂投放档位
    def property_detergent_dispense_level(self) -> PropertyDetergentDispenseLevel:
        return self.properties[PropertyDetergentDispenseLevel.IID] # type: ignore[no-any-return]

    # 柔顺剂投放档位
    def property_softener_dispense_level(self) -> PropertySoftenerDispenseLevel:
        return self.properties[PropertySoftenerDispenseLevel.IID] # type: ignore[no-any-return]

    # 屏幕亮度
    def property_brightness(self) -> PropertyBrightness:
        return self.properties[PropertyBrightness.IID] # type: ignore[no-any-return]

    # 洗涤运行控制
    def property_wash_run_control(self) -> PropertyWashRunControl:
        return self.properties[PropertyWashRunControl.IID] # type: ignore[no-any-return]

    # 电机运行模式
    def property_motor_run_mode(self) -> PropertyMotorRunMode:
        return self.properties[PropertyMotorRunMode.IID] # type: ignore[no-any-return]

    # 预约洗涤完成时间开关
    def property_on26(self) -> PropertyOn26:
        return self.properties[PropertyOn26.IID] # type: ignore[no-any-return]

    # ECO
    def property_on27(self) -> PropertyOn27:
        return self.properties[PropertyOn27.IID] # type: ignore[no-any-return]

    # 标准
    def property_on28(self) -> PropertyOn28:
        return self.properties[PropertyOn28.IID] # type: ignore[no-any-return]

    # 加速
    def property_on29(self) -> PropertyOn29:
        return self.properties[PropertyOn29.IID] # type: ignore[no-any-return]

    # 夜间
    def property_on30(self) -> PropertyOn30:
        return self.properties[PropertyOn30.IID] # type: ignore[no-any-return]


    # 打开门
    def action_open_door(self) -> ActionOpenDoor:
        return self.actions[ActionOpenDoor.IID] # type: ignore[no-any-return]


