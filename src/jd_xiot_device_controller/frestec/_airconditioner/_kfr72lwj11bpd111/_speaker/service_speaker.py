from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_volume import PropertyVolume
from .properties.property_mute import PropertyMute

# 扬声器
class ServiceSpeaker(ServiceController):
    IID: int = 129
    TYPE: str = "urn:jd-spec:service:speaker:0000781c:frestec:kfr-72lw_j11bpd11-1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "speaker"
        self.description["zh-CN"] = "扬声器"

        self.properties[PropertyVolume.IID] = PropertyVolume()
        self.properties[PropertyMute.IID] = PropertyMute()



    # 音量
    def property_volume(self) -> PropertyVolume:
        return self.properties[PropertyVolume.IID] # type: ignore[no-any-return]

    # 打开语音
    def property_mute(self) -> PropertyMute:
        return self.properties[PropertyMute.IID] # type: ignore[no-any-return]



