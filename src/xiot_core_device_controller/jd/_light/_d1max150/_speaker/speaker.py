from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.volume import Volume
from .properties.mute import Mute

# 扬声器
class Speaker(ServiceController):
    IID: int = 129
    TYPE: str = "urn:jd-spec:service:speaker:0000781c:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "speaker"
        self.description["zh-CN"] = "扬声器"

        self.properties[Volume.IID] = Volume()
        self.properties[Mute.IID] = Mute()



    # 音量
    def volume_(self) -> Volume:
        return self.properties[Volume.IID] # type: ignore[no-any-return]

    # 静音
    def mute_(self) -> Mute:
        return self.properties[Mute.IID] # type: ignore[no-any-return]



