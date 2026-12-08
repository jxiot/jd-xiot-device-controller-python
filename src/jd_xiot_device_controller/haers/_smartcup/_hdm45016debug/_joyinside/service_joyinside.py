from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_bot_id import PropertyBotId

# JoyInside
class ServiceJoyinside(ServiceController):
    IID: int = 144
    TYPE: str = "urn:jd-spec:service:joyinside:00034001:haers:hdm_450_16_debug:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "JoyInside"
        self.description["zh-CN"] = "JoyInside"

        self.properties[PropertyBotId.IID] = PropertyBotId()



    # 机器人ID
    def property_bot_id(self) -> PropertyBotId:
        return self.properties[PropertyBotId.IID] # type: ignore[no-any-return]



