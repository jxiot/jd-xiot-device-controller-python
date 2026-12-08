from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_say_v2 import ActionSayV2


from .properties.property_format_v2 import PropertyFormatV2
from .properties.property_content_v2 import PropertyContentV2

# 语音服务
class ServiceVoiceV2(ServiceController):
    IID: int = 144
    TYPE: str = "urn:jd-spec:service:voice:00000001:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Voice Service"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "语音服务"

        self.properties[PropertyFormatV2.IID] = PropertyFormatV2()
        self.properties[PropertyContentV2.IID] = PropertyContentV2()

        self.actions[ActionSayV2.IID] = ActionSayV2()


    # 格式
    def property_format_v2(self) -> PropertyFormatV2:
        return self.properties[PropertyFormatV2.IID] # type: ignore[no-any-return]

    # 内容
    def property_content_v2(self) -> PropertyContentV2:
        return self.properties[PropertyContentV2.IID] # type: ignore[no-any-return]


    # 说话
    def action_say_v2(self) -> ActionSayV2:
        return self.actions[ActionSayV2.IID] # type: ignore[no-any-return]


