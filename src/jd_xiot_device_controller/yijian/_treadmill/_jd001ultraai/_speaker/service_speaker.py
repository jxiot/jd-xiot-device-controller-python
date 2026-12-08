from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_volume import PropertyVolume
from .properties.property_audio_enabled import PropertyAudioEnabled

# 扬声器
class ServiceSpeaker(ServiceController):
    IID: int = 129
    TYPE: str = "urn:jd-spec:service:speaker:0000781c:yijian:jd001ultra_ai:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "speaker"
        self.description["zh-CN"] = "扬声器"

        self.properties[PropertyVolume.IID] = PropertyVolume()
        self.properties[PropertyAudioEnabled.IID] = PropertyAudioEnabled()



    # 音量
    def property_volume(self) -> PropertyVolume:
        return self.properties[PropertyVolume.IID] # type: ignore[no-any-return]

    # 音频使能
    def property_audio_enabled(self) -> PropertyAudioEnabled:
        return self.properties[PropertyAudioEnabled.IID] # type: ignore[no-any-return]



