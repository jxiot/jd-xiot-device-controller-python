from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_create_groups_v2 import ActionCreateGroupsV2
from .actions.action_delete_groups_v2 import ActionDeleteGroupsV2
from .actions.action_get_group_info_v2 import ActionGetGroupInfoV2
from .actions.action_add_devices_to_group_v2 import ActionAddDevicesToGroupV2
from .actions.action_remove_devices_from_group_v2 import ActionRemoveDevicesFromGroupV2
from .actions.action_get_groups_list_v2 import ActionGetGroupsListV2
from .actions.action_update_group_v2 import ActionUpdateGroupV2

from .events.event_device_joined_group_v2 import EventDeviceJoinedGroupV2

from .properties.property_group_did_v2 import PropertyGroupDidV2
from .properties.property_did_v2 import PropertyDidV2

# 组管理
class ServiceGroupManagementV2(ServiceController):
    IID: int = 4
    TYPE: str = "urn:jd-spec:service:group-management:00000ce5:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Group Mangement"
        self.description["zh-CN"] = "组管理"

        self.properties[PropertyGroupDidV2.IID] = PropertyGroupDidV2()
        self.properties[PropertyDidV2.IID] = PropertyDidV2()

        self.actions[ActionCreateGroupsV2.IID] = ActionCreateGroupsV2()
        self.actions[ActionDeleteGroupsV2.IID] = ActionDeleteGroupsV2()
        self.actions[ActionGetGroupInfoV2.IID] = ActionGetGroupInfoV2()
        self.actions[ActionAddDevicesToGroupV2.IID] = ActionAddDevicesToGroupV2()
        self.actions[ActionRemoveDevicesFromGroupV2.IID] = ActionRemoveDevicesFromGroupV2()
        self.actions[ActionGetGroupsListV2.IID] = ActionGetGroupsListV2()
        self.actions[ActionUpdateGroupV2.IID] = ActionUpdateGroupV2()

        self.events[EventDeviceJoinedGroupV2.IID] = EventDeviceJoinedGroupV2()

    # 组did
    def property_group_did_v2(self) -> PropertyGroupDidV2:
        return self.properties[PropertyGroupDidV2.IID] # type: ignore[no-any-return]

    # 设备did
    def property_did_v2(self) -> PropertyDidV2:
        return self.properties[PropertyDidV2.IID] # type: ignore[no-any-return]


    # 创建组
    def action_create_groups_v2(self) -> ActionCreateGroupsV2:
        return self.actions[ActionCreateGroupsV2.IID] # type: ignore[no-any-return]

    # 删除组
    def action_delete_groups_v2(self) -> ActionDeleteGroupsV2:
        return self.actions[ActionDeleteGroupsV2.IID] # type: ignore[no-any-return]

    # 获取组信息
    def action_get_group_info_v2(self) -> ActionGetGroupInfoV2:
        return self.actions[ActionGetGroupInfoV2.IID] # type: ignore[no-any-return]

    # 将设备添加到群组
    def action_add_devices_to_group_v2(self) -> ActionAddDevicesToGroupV2:
        return self.actions[ActionAddDevicesToGroupV2.IID] # type: ignore[no-any-return]

    # 从组中移除设备
    def action_remove_devices_from_group_v2(self) -> ActionRemoveDevicesFromGroupV2:
        return self.actions[ActionRemoveDevicesFromGroupV2.IID] # type: ignore[no-any-return]

    # 获取组列表
    def action_get_groups_list_v2(self) -> ActionGetGroupsListV2:
        return self.actions[ActionGetGroupsListV2.IID] # type: ignore[no-any-return]

    # 更新组内设备
    def action_update_group_v2(self) -> ActionUpdateGroupV2:
        return self.actions[ActionUpdateGroupV2.IID] # type: ignore[no-any-return]


    # 设备加入了组
    def event_device_joined_group_v2(self) -> EventDeviceJoinedGroupV2:
        return self.events[EventDeviceJoinedGroupV2.IID] # type: ignore[no-any-return]

