from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_tare import ActionTare


from .properties.property_stable_weight import PropertyStableWeight
from .properties.property_unit import PropertyUnit
from .properties.property_humidity import PropertyHumidity
from .properties.property_temperature import PropertyTemperature

# 电子秤
class ServiceScale(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:scale:00000005:zssjwsm:in4905whr:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Scale"
        self.description["zh-CN"] = "电子秤"

        self.properties[PropertyStableWeight.IID] = PropertyStableWeight()
        self.properties[PropertyUnit.IID] = PropertyUnit()
        self.properties[PropertyHumidity.IID] = PropertyHumidity()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()

        self.actions[ActionTare.IID] = ActionTare()


    # 稳定重量
    def property_stable_weight(self) -> PropertyStableWeight:
        return self.properties[PropertyStableWeight.IID] # type: ignore[no-any-return]

    # 单位切换
    def property_unit(self) -> PropertyUnit:
        return self.properties[PropertyUnit.IID] # type: ignore[no-any-return]

    # 电子秤湿度
    def property_humidity(self) -> PropertyHumidity:
        return self.properties[PropertyHumidity.IID] # type: ignore[no-any-return]

    # 电子秤温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]


    # 去皮
    def action_tare(self) -> ActionTare:
        return self.actions[ActionTare.IID] # type: ignore[no-any-return]


