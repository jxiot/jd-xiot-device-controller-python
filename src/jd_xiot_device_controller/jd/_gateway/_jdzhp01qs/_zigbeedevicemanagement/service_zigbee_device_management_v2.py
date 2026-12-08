from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_permit_join_v2 import ActionPermitJoinV2
from .actions.action_forbid_join_v2 import ActionForbidJoinV2
from .actions.action_remove_device_v2 import ActionRemoveDeviceV2

from .events.event_device_removed_v2 import EventDeviceRemovedV2
from .events.event_device_added_v2 import EventDeviceAddedV2

from .properties.property_did_v2 import PropertyDidV2
from .properties.property_time_out_v2 import PropertyTimeOutV2
from .properties.property_pid_v2 import PropertyPidV2
from .properties.property_device_type_v2 import PropertyDeviceTypeV2
from .properties.property_device_info_c_v2 import PropertyDeviceInfoCV2

# zigbee设备管理服务
class ServiceZigbeeDeviceManagementV2(ServiceController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:service:zigbee-device-management:00000e77:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "zigbee-device-management"
        self.description["zh-CN"] = "zigbee设备管理服务"

        self.properties[PropertyDidV2.IID] = PropertyDidV2()
        self.properties[PropertyTimeOutV2.IID] = PropertyTimeOutV2()
        self.properties[PropertyPidV2.IID] = PropertyPidV2()
        self.properties[PropertyDeviceTypeV2.IID] = PropertyDeviceTypeV2()
        self.properties[PropertyDeviceInfoCV2.IID] = PropertyDeviceInfoCV2()

        self.actions[ActionPermitJoinV2.IID] = ActionPermitJoinV2()
        self.actions[ActionForbidJoinV2.IID] = ActionForbidJoinV2()
        self.actions[ActionRemoveDeviceV2.IID] = ActionRemoveDeviceV2()

        self.events[EventDeviceRemovedV2.IID] = EventDeviceRemovedV2()
        self.events[EventDeviceAddedV2.IID] = EventDeviceAddedV2()

    # 设备did
    def property_did_v2(self) -> PropertyDidV2:
        return self.properties[PropertyDidV2.IID] # type: ignore[no-any-return]

    # 超时时间
    def property_time_out_v2(self) -> PropertyTimeOutV2:
        return self.properties[PropertyTimeOutV2.IID] # type: ignore[no-any-return]

    # 产品ID
    def property_pid_v2(self) -> PropertyPidV2:
        return self.properties[PropertyPidV2.IID] # type: ignore[no-any-return]

    # 设备类型
    def property_device_type_v2(self) -> PropertyDeviceTypeV2:
        return self.properties[PropertyDeviceTypeV2.IID] # type: ignore[no-any-return]

    # 设备信息
    def property_device_info_c_v2(self) -> PropertyDeviceInfoCV2:
        return self.properties[PropertyDeviceInfoCV2.IID] # type: ignore[no-any-return]


    # 开启组网
    def action_permit_join_v2(self) -> ActionPermitJoinV2:
        return self.actions[ActionPermitJoinV2.IID] # type: ignore[no-any-return]

    # 关闭组网
    def action_forbid_join_v2(self) -> ActionForbidJoinV2:
        return self.actions[ActionForbidJoinV2.IID] # type: ignore[no-any-return]

    # 删除设备
    def action_remove_device_v2(self) -> ActionRemoveDeviceV2:
        return self.actions[ActionRemoveDeviceV2.IID] # type: ignore[no-any-return]


    # 设备删除
    def event_device_removed_v2(self) -> EventDeviceRemovedV2:
        return self.events[EventDeviceRemovedV2.IID] # type: ignore[no-any-return]

    # 设备添加
    def event_device_added_v2(self) -> EventDeviceAddedV2:
        return self.events[EventDeviceAddedV2.IID] # type: ignore[no-any-return]

