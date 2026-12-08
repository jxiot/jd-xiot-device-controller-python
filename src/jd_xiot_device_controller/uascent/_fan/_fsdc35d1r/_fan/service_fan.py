from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_exception import PropertyException
from .properties.property_on import PropertyOn
from .properties.property_fan_timed_shutdown_hour import PropertyFanTimedShutdownHour
from .properties.property_fan_swing import PropertyFanSwing
from .properties.property_fan_level import PropertyFanLevel
from .properties.property_digital_display import PropertyDigitalDisplay

# 风扇
class ServiceFan(ServiceController):
    IID: int = 1025
    TYPE: str = "urn:jd-spec:service:fan:0000000e:uascent:fs-dc35d1r:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Fan"
        self.description["zh-CN"] = "风扇"

        self.properties[PropertyException.IID] = PropertyException()
        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyFanTimedShutdownHour.IID] = PropertyFanTimedShutdownHour()
        self.properties[PropertyFanSwing.IID] = PropertyFanSwing()
        self.properties[PropertyFanLevel.IID] = PropertyFanLevel()
        self.properties[PropertyDigitalDisplay.IID] = PropertyDigitalDisplay()



    # 异常
    def property_exception(self) -> PropertyException:
        return self.properties[PropertyException.IID] # type: ignore[no-any-return]

    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    #  定时关机（小时）
    def property_fan_timed_shutdown_hour(self) -> PropertyFanTimedShutdownHour:
        return self.properties[PropertyFanTimedShutdownHour.IID] # type: ignore[no-any-return]

    # 扫风
    def property_fan_swing(self) -> PropertyFanSwing:
        return self.properties[PropertyFanSwing.IID] # type: ignore[no-any-return]

    # 风速
    def property_fan_level(self) -> PropertyFanLevel:
        return self.properties[PropertyFanLevel.IID] # type: ignore[no-any-return]

    # 数显
    def property_digital_display(self) -> PropertyDigitalDisplay:
        return self.properties[PropertyDigitalDisplay.IID] # type: ignore[no-any-return]



