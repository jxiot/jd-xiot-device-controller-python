from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_play import ActionPlay


from .properties.property_format import PropertyFormat
from .properties.property_content import PropertyContent
from .properties.property_vendor_id import PropertyVendorId
from .properties.property_bot_id import PropertyBotId
from .properties.property_app_id import PropertyAppId
from .properties.property_full_duplex import PropertyFullDuplex
from .properties.property_persistent_dialogue import PropertyPersistentDialogue
from .properties.property_voice_wake_up import PropertyVoiceWakeUp
from .properties.property_nearby_wake_up import PropertyNearbyWakeUp

# JoyInside
class ServiceJoyinside(ServiceController):
    IID: int = 144
    TYPE: str = "urn:jd-spec:service:joyinside:00034001:zc688:jz-ai1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "JoyInside"
        self.description["zh-CN"] = "JoyInside"

        self.properties[PropertyFormat.IID] = PropertyFormat()
        self.properties[PropertyContent.IID] = PropertyContent()
        self.properties[PropertyVendorId.IID] = PropertyVendorId()
        self.properties[PropertyBotId.IID] = PropertyBotId()
        self.properties[PropertyAppId.IID] = PropertyAppId()
        self.properties[PropertyFullDuplex.IID] = PropertyFullDuplex()
        self.properties[PropertyPersistentDialogue.IID] = PropertyPersistentDialogue()
        self.properties[PropertyVoiceWakeUp.IID] = PropertyVoiceWakeUp()
        self.properties[PropertyNearbyWakeUp.IID] = PropertyNearbyWakeUp()

        self.actions[ActionPlay.IID] = ActionPlay()


    # 格式
    def property_format(self) -> PropertyFormat:
        return self.properties[PropertyFormat.IID] # type: ignore[no-any-return]

    # 内容
    def property_content(self) -> PropertyContent:
        return self.properties[PropertyContent.IID] # type: ignore[no-any-return]

    # 厂商ID
    def property_vendor_id(self) -> PropertyVendorId:
        return self.properties[PropertyVendorId.IID] # type: ignore[no-any-return]

    # 机器人ID
    def property_bot_id(self) -> PropertyBotId:
        return self.properties[PropertyBotId.IID] # type: ignore[no-any-return]

    # 应用ID
    def property_app_id(self) -> PropertyAppId:
        return self.properties[PropertyAppId.IID] # type: ignore[no-any-return]

    # 全双工
    def property_full_duplex(self) -> PropertyFullDuplex:
        return self.properties[PropertyFullDuplex.IID] # type: ignore[no-any-return]

    # 连续对话
    def property_persistent_dialogue(self) -> PropertyPersistentDialogue:
        return self.properties[PropertyPersistentDialogue.IID] # type: ignore[no-any-return]

    # 语音唤醒
    def property_voice_wake_up(self) -> PropertyVoiceWakeUp:
        return self.properties[PropertyVoiceWakeUp.IID] # type: ignore[no-any-return]

    # 就近唤醒
    def property_nearby_wake_up(self) -> PropertyNearbyWakeUp:
        return self.properties[PropertyNearbyWakeUp.IID] # type: ignore[no-any-return]


    # 播放
    def action_play(self) -> ActionPlay:
        return self.actions[ActionPlay.IID] # type: ignore[no-any-return]


