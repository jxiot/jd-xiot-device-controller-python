from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_turn import PropertyTurn
from .properties.property_duration import PropertyDuration

# 对话
class ServiceDialogue(ServiceController):
    IID: int = 134
    TYPE: str = "urn:jd:service:dialogue:0000a015:vanward:a6prox:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Dialogue"
        self.description["zh-CN"] = "对话"

        self.properties[PropertyTurn.IID] = PropertyTurn()
        self.properties[PropertyDuration.IID] = PropertyDuration()



    # 轮次
    def property_turn(self) -> PropertyTurn:
        return self.properties[PropertyTurn.IID] # type: ignore[no-any-return]

    # 超时时长
    def property_duration(self) -> PropertyDuration:
        return self.properties[PropertyDuration.IID] # type: ignore[no-any-return]



