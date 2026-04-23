from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.add_devices_to_group import AddDevicesToGroup
from .actions.remove_devices_from_group import RemoveDevicesFromGroup
from .actions.get_groups import GetGroups

from .events.device_joined_group import DeviceJoinedGroup

from .properties.group_addr import GroupAddr
from .properties.code import Code

# 组管理
class GroupManagement(ServiceController):
    IID: int = 131
    TYPE: str = "urn:jd-spec:service:group-management:00000ce5:jd:jdznxtd01sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Group Mangement"
        self.description["zh-CN"] = "组管理"

        self.properties[GroupAddr.IID] = GroupAddr()
        self.properties[Code.IID] = Code()

        self.actions[AddDevicesToGroup.IID] = AddDevicesToGroup()
        self.actions[RemoveDevicesFromGroup.IID] = RemoveDevicesFromGroup()
        self.actions[GetGroups.IID] = GetGroups()

        self.events[DeviceJoinedGroup.IID] = DeviceJoinedGroup()

    # 组短地址
    def group_addr_(self) -> GroupAddr:
        return self.properties[GroupAddr.IID] # type: ignore[no-any-return]

    # 回复码
    def code_(self) -> Code:
        return self.properties[Code.IID] # type: ignore[no-any-return]


    # 将设备添加到群组
    def add_devices_to_group_(self) -> AddDevicesToGroup:
        return self.actions[AddDevicesToGroup.IID] # type: ignore[no-any-return]

    # 从组中移除设备
    def remove_devices_from_group_(self) -> RemoveDevicesFromGroup:
        return self.actions[RemoveDevicesFromGroup.IID] # type: ignore[no-any-return]

    # 获取组信息
    def get_groups_(self) -> GetGroups:
        return self.actions[GetGroups.IID] # type: ignore[no-any-return]


    # 设备加入了组
    def device_joined_group_(self) -> DeviceJoinedGroup:
        return self.events[DeviceJoinedGroup.IID] # type: ignore[no-any-return]

