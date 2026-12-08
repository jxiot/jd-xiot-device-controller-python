from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_battery_level import PropertyBatteryLevel
from .properties.property_charging_state import PropertyChargingState

# 电池
class ServiceBattery(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:battery:00000001:zssjwsm:in4905whr:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Battery"
        self.description["zh-CN"] = "电池"

        self.properties[PropertyBatteryLevel.IID] = PropertyBatteryLevel()
        self.properties[PropertyChargingState.IID] = PropertyChargingState()



    # 电量状态
    def property_battery_level(self) -> PropertyBatteryLevel:
        return self.properties[PropertyBatteryLevel.IID] # type: ignore[no-any-return]

    # 充电状态
    def property_charging_state(self) -> PropertyChargingState:
        return self.properties[PropertyChargingState.IID] # type: ignore[no-any-return]



