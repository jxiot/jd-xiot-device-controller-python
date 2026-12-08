from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_open_curtain_v2 import ActionOpenCurtainV2
from .actions.action_close_curtain_v2 import ActionCloseCurtainV2
from .actions.action_stop_curtain_v2 import ActionStopCurtainV2
from .actions.action_send_easylink_v2 import ActionSendEasylinkV2


from .properties.property_target_position_v2 import PropertyTargetPositionV2

# 窗帘面板
class ServiceCurtainPanel143V2(ServiceController):
    IID: int = 143
    TYPE: str = "urn:jd-spec:service:curtain-panel:00000001:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Curtain Panel"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "窗帘面板"

        self.properties[PropertyTargetPositionV2.IID] = PropertyTargetPositionV2()

        self.actions[ActionOpenCurtainV2.IID] = ActionOpenCurtainV2()
        self.actions[ActionCloseCurtainV2.IID] = ActionCloseCurtainV2()
        self.actions[ActionStopCurtainV2.IID] = ActionStopCurtainV2()
        self.actions[ActionSendEasylinkV2.IID] = ActionSendEasylinkV2()


    # 目标位置
    def property_target_position_v2(self) -> PropertyTargetPositionV2:
        return self.properties[PropertyTargetPositionV2.IID] # type: ignore[no-any-return]


    # 打开窗帘
    def action_open_curtain_v2(self) -> ActionOpenCurtainV2:
        return self.actions[ActionOpenCurtainV2.IID] # type: ignore[no-any-return]

    # 关闭窗帘
    def action_close_curtain_v2(self) -> ActionCloseCurtainV2:
        return self.actions[ActionCloseCurtainV2.IID] # type: ignore[no-any-return]

    # 暂停窗帘
    def action_stop_curtain_v2(self) -> ActionStopCurtainV2:
        return self.actions[ActionStopCurtainV2.IID] # type: ignore[no-any-return]

    # 发出爽连指令
    def action_send_easylink_v2(self) -> ActionSendEasylinkV2:
        return self.actions[ActionSendEasylinkV2.IID] # type: ignore[no-any-return]


