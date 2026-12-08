from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_exception import PropertyException
from .properties.property_on import PropertyOn
from .properties.property_mode import PropertyMode
from .properties.property_target_temperature import PropertyTargetTemperature
from .properties.property_fan_level import PropertyFanLevel
from .properties.property_fan_horizontal_swing import PropertyFanHorizontalSwing
from .properties.property_fan_vertical_swing import PropertyFanVerticalSwing
from .properties.property_enhance import PropertyEnhance
from .properties.property_sleep import PropertySleep
from .properties.property_eco import PropertyEco
from .properties.property_cleanout import PropertyCleanout
from .properties.property_electric_auxiliary_heating import PropertyElectricAuxiliaryHeating
from .properties.property_digital_display import PropertyDigitalDisplay
from .properties.property_current_temperature import PropertyCurrentTemperature
from .properties.property_mute import PropertyMute
from .properties.property_sterilization import PropertySterilization
from .properties.property_fan_function import PropertyFanFunction

# 空调
class ServiceAirConditioner(ServiceController):
    IID: int = 1025
    TYPE: str = "urn:jd-spec:service:air-conditioner:000007d6:mbo:mbo001:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Air Conditioner"
        self.description["zh-CN"] = "空调"

        self.properties[PropertyException.IID] = PropertyException()
        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyMode.IID] = PropertyMode()
        self.properties[PropertyTargetTemperature.IID] = PropertyTargetTemperature()
        self.properties[PropertyFanLevel.IID] = PropertyFanLevel()
        self.properties[PropertyFanHorizontalSwing.IID] = PropertyFanHorizontalSwing()
        self.properties[PropertyFanVerticalSwing.IID] = PropertyFanVerticalSwing()
        self.properties[PropertyEnhance.IID] = PropertyEnhance()
        self.properties[PropertySleep.IID] = PropertySleep()
        self.properties[PropertyEco.IID] = PropertyEco()
        self.properties[PropertyCleanout.IID] = PropertyCleanout()
        self.properties[PropertyElectricAuxiliaryHeating.IID] = PropertyElectricAuxiliaryHeating()
        self.properties[PropertyDigitalDisplay.IID] = PropertyDigitalDisplay()
        self.properties[PropertyCurrentTemperature.IID] = PropertyCurrentTemperature()
        self.properties[PropertyMute.IID] = PropertyMute()
        self.properties[PropertySterilization.IID] = PropertySterilization()
        self.properties[PropertyFanFunction.IID] = PropertyFanFunction()



    # 异常
    def property_exception(self) -> PropertyException:
        return self.properties[PropertyException.IID] # type: ignore[no-any-return]

    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 模式
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]

    # 目标温度
    def property_target_temperature(self) -> PropertyTargetTemperature:
        return self.properties[PropertyTargetTemperature.IID] # type: ignore[no-any-return]

    # 风速
    def property_fan_level(self) -> PropertyFanLevel:
        return self.properties[PropertyFanLevel.IID] # type: ignore[no-any-return]

    # 左右扫风
    def property_fan_horizontal_swing(self) -> PropertyFanHorizontalSwing:
        return self.properties[PropertyFanHorizontalSwing.IID] # type: ignore[no-any-return]

    # 上下扫风
    def property_fan_vertical_swing(self) -> PropertyFanVerticalSwing:
        return self.properties[PropertyFanVerticalSwing.IID] # type: ignore[no-any-return]

    # 强力
    def property_enhance(self) -> PropertyEnhance:
        return self.properties[PropertyEnhance.IID] # type: ignore[no-any-return]

    # 睡眠
    def property_sleep(self) -> PropertySleep:
        return self.properties[PropertySleep.IID] # type: ignore[no-any-return]

    # ECO
    def property_eco(self) -> PropertyEco:
        return self.properties[PropertyEco.IID] # type: ignore[no-any-return]

    # 清洁
    def property_cleanout(self) -> PropertyCleanout:
        return self.properties[PropertyCleanout.IID] # type: ignore[no-any-return]

    # 电辅热
    def property_electric_auxiliary_heating(self) -> PropertyElectricAuxiliaryHeating:
        return self.properties[PropertyElectricAuxiliaryHeating.IID] # type: ignore[no-any-return]

    # 数显
    def property_digital_display(self) -> PropertyDigitalDisplay:
        return self.properties[PropertyDigitalDisplay.IID] # type: ignore[no-any-return]

    # 当前温度
    def property_current_temperature(self) -> PropertyCurrentTemperature:
        return self.properties[PropertyCurrentTemperature.IID] # type: ignore[no-any-return]

    # 静音
    def property_mute(self) -> PropertyMute:
        return self.properties[PropertyMute.IID] # type: ignore[no-any-return]

    # 灭菌健康
    def property_sterilization(self) -> PropertySterilization:
        return self.properties[PropertySterilization.IID] # type: ignore[no-any-return]

    # 机型功能
    def property_fan_function(self) -> PropertyFanFunction:
        return self.properties[PropertyFanFunction.IID] # type: ignore[no-any-return]



