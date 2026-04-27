from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_add_devices_to_group import ActionAddDevicesToGroup
from .actions.action_remove_devices_from_group import ActionRemoveDevicesFromGroup
from .actions.action_get_groups import ActionGetGroups

from .events.event_device_joined_group import EventDeviceJoinedGroup

from .properties.property_group_addr import PropertyGroupAddr
from .properties.property_code import PropertyCode

# 组管理
class ServiceGroupManagement(ServiceController):
    IID: int = 131
    TYPE: str = "urn:jd-spec:service:group-management:00000ce5:jd:jdznxtd02sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Group Mangement"
        self.description["zh-CN"] = "组管理"

        self.properties[PropertyGroupAddr.IID] = PropertyGroupAddr()
        self.properties[PropertyCode.IID] = PropertyCode()

        self.actions[ActionAddDevicesToGroup.IID] = ActionAddDevicesToGroup()
        self.actions[ActionRemoveDevicesFromGroup.IID] = ActionRemoveDevicesFromGroup()
        self.actions[ActionGetGroups.IID] = ActionGetGroups()

        self.events[EventDeviceJoinedGroup.IID] = EventDeviceJoinedGroup()

    # 组短地址
    def property_group_addr_(self) -> PropertyGroupAddr:
        return self.properties[PropertyGroupAddr.IID] # type: ignore[no-any-return]

    # 回复码
    def property_code_(self) -> PropertyCode:
        return self.properties[PropertyCode.IID] # type: ignore[no-any-return]


    # 将设备添加到群组
    def action_add_devices_to_group_(self) -> ActionAddDevicesToGroup:
        return self.actions[ActionAddDevicesToGroup.IID] # type: ignore[no-any-return]

    # 从组中移除设备
    def action_remove_devices_from_group_(self) -> ActionRemoveDevicesFromGroup:
        return self.actions[ActionRemoveDevicesFromGroup.IID] # type: ignore[no-any-return]

    # 获取组信息
    def action_get_groups_(self) -> ActionGetGroups:
        return self.actions[ActionGetGroups.IID] # type: ignore[no-any-return]


    # 设备加入了组
    def event_device_joined_group_(self) -> EventDeviceJoinedGroup:
        return self.events[EventDeviceJoinedGroup.IID] # type: ignore[no-any-return]

