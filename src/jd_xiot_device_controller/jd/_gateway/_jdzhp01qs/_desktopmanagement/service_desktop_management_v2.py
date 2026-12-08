from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_add_desktop_v2 import ActionAddDesktopV2
from .actions.action_delete_desktop_v2 import ActionDeleteDesktopV2
from .actions.action_update_desktop_v2 import ActionUpdateDesktopV2
from .actions.action_get_desktop_v2 import ActionGetDesktopV2
from .actions.action_add_desktop_card_v2 import ActionAddDesktopCardV2
from .actions.action_delete_desktop_card_v2 import ActionDeleteDesktopCardV2
from .actions.action_update_desktop_card_v2 import ActionUpdateDesktopCardV2
from .actions.action_get_desktop_card_v2 import ActionGetDesktopCardV2


from .properties.property_desk_number_v2 import PropertyDeskNumberV2
from .properties.property_desk_card_number_v2 import PropertyDeskCardNumberV2
from .properties.property_content_v2 import PropertyContentV2

# 桌面管理
class ServiceDesktopManagementV2(ServiceController):
    IID: int = 21
    TYPE: str = "urn:jd-spec:service:desktop-management:00000e8b:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Desktop Management"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "桌面管理"

        self.properties[PropertyDeskNumberV2.IID] = PropertyDeskNumberV2()
        self.properties[PropertyDeskCardNumberV2.IID] = PropertyDeskCardNumberV2()
        self.properties[PropertyContentV2.IID] = PropertyContentV2()

        self.actions[ActionAddDesktopV2.IID] = ActionAddDesktopV2()
        self.actions[ActionDeleteDesktopV2.IID] = ActionDeleteDesktopV2()
        self.actions[ActionUpdateDesktopV2.IID] = ActionUpdateDesktopV2()
        self.actions[ActionGetDesktopV2.IID] = ActionGetDesktopV2()
        self.actions[ActionAddDesktopCardV2.IID] = ActionAddDesktopCardV2()
        self.actions[ActionDeleteDesktopCardV2.IID] = ActionDeleteDesktopCardV2()
        self.actions[ActionUpdateDesktopCardV2.IID] = ActionUpdateDesktopCardV2()
        self.actions[ActionGetDesktopCardV2.IID] = ActionGetDesktopCardV2()


    # 桌面编号
    def property_desk_number_v2(self) -> PropertyDeskNumberV2:
        return self.properties[PropertyDeskNumberV2.IID] # type: ignore[no-any-return]

    # 桌面卡片编号
    def property_desk_card_number_v2(self) -> PropertyDeskCardNumberV2:
        return self.properties[PropertyDeskCardNumberV2.IID] # type: ignore[no-any-return]

    # 内容
    def property_content_v2(self) -> PropertyContentV2:
        return self.properties[PropertyContentV2.IID] # type: ignore[no-any-return]


    # 添加桌面
    def action_add_desktop_v2(self) -> ActionAddDesktopV2:
        return self.actions[ActionAddDesktopV2.IID] # type: ignore[no-any-return]

    # 删除桌面
    def action_delete_desktop_v2(self) -> ActionDeleteDesktopV2:
        return self.actions[ActionDeleteDesktopV2.IID] # type: ignore[no-any-return]

    # 更新桌面
    def action_update_desktop_v2(self) -> ActionUpdateDesktopV2:
        return self.actions[ActionUpdateDesktopV2.IID] # type: ignore[no-any-return]

    # 查询桌面
    def action_get_desktop_v2(self) -> ActionGetDesktopV2:
        return self.actions[ActionGetDesktopV2.IID] # type: ignore[no-any-return]

    # 添加桌面卡片
    def action_add_desktop_card_v2(self) -> ActionAddDesktopCardV2:
        return self.actions[ActionAddDesktopCardV2.IID] # type: ignore[no-any-return]

    # 删除桌面卡片
    def action_delete_desktop_card_v2(self) -> ActionDeleteDesktopCardV2:
        return self.actions[ActionDeleteDesktopCardV2.IID] # type: ignore[no-any-return]

    # 更新桌面卡片
    def action_update_desktop_card_v2(self) -> ActionUpdateDesktopCardV2:
        return self.actions[ActionUpdateDesktopCardV2.IID] # type: ignore[no-any-return]

    # 查询桌面卡片
    def action_get_desktop_card_v2(self) -> ActionGetDesktopCardV2:
        return self.actions[ActionGetDesktopCardV2.IID] # type: ignore[no-any-return]


