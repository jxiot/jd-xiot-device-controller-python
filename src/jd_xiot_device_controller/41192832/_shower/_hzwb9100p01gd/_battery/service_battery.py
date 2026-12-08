from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_battery_level import PropertyBatteryLevel

# 电池
class ServiceBattery(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:jd-spec:service:battery:00000001:41192832:hzwb9100-p01gd:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Battery status service"
        self.description["zh-CN"] = "电池"

        self.properties[PropertyBatteryLevel.IID] = PropertyBatteryLevel()



    # 电池电量
    def property_battery_level(self) -> PropertyBatteryLevel:
        return self.properties[PropertyBatteryLevel.IID] # type: ignore[no-any-return]



