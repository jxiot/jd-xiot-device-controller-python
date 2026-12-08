from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_mute import PropertyMute

# 麦克风
class ServiceMicrophone(ServiceController):
    IID: int = 148
    TYPE: str = "urn:jd:service:microphone:00000106:zc688:jz-ai1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Microphone"
        self.description["zh-CN"] = "麦克风"

        self.properties[PropertyMute.IID] = PropertyMute()



    # 静音
    def property_mute(self) -> PropertyMute:
        return self.properties[PropertyMute.IID] # type: ignore[no-any-return]



