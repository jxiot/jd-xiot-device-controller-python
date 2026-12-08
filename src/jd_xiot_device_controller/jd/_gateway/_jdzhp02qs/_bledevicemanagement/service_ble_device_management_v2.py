from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_start_scan_device_v2 import ActionStartScanDeviceV2
from .actions.action_stop_scan_device_v2 import ActionStopScanDeviceV2
from .actions.action_get_scan_result_v2 import ActionGetScanResultV2
from .actions.action_add_device_v2 import ActionAddDeviceV2
from .actions.action_remove_device_v2 import ActionRemoveDeviceV2
from .actions.action_get_device_rssi_v2 import ActionGetDeviceRssiV2
from .actions.action_add_devices_v2 import ActionAddDevicesV2

from .events.event_device_removed_v2 import EventDeviceRemovedV2
from .events.event_device_added_v2 import EventDeviceAddedV2

from .properties.property_ble_mac_v2 import PropertyBleMacV2
from .properties.property_time_out_v2 import PropertyTimeOutV2
from .properties.property_did_v2 import PropertyDidV2
from .properties.property_device_type_v2 import PropertyDeviceTypeV2
from .properties.property_rssi_v2 import PropertyRssiV2
from .properties.property_device_info_c_v2 import PropertyDeviceInfoCV2
from .properties.property_device_rssi_c_v2 import PropertyDeviceRssiCV2
from .properties.property_status_code_v2 import PropertyStatusCodeV2

# 蓝牙设备管理服务
class ServiceBleDeviceManagementV2(ServiceController):
    IID: int = 6
    TYPE: str = "urn:jd-spec:service:ble-device-management:00000e76:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "ble-device-management"
        self.description["zh-CN"] = "蓝牙设备管理服务"

        self.properties[PropertyBleMacV2.IID] = PropertyBleMacV2()
        self.properties[PropertyTimeOutV2.IID] = PropertyTimeOutV2()
        self.properties[PropertyDidV2.IID] = PropertyDidV2()
        self.properties[PropertyDeviceTypeV2.IID] = PropertyDeviceTypeV2()
        self.properties[PropertyRssiV2.IID] = PropertyRssiV2()
        self.properties[PropertyDeviceInfoCV2.IID] = PropertyDeviceInfoCV2()
        self.properties[PropertyDeviceRssiCV2.IID] = PropertyDeviceRssiCV2()
        self.properties[PropertyStatusCodeV2.IID] = PropertyStatusCodeV2()

        self.actions[ActionStartScanDeviceV2.IID] = ActionStartScanDeviceV2()
        self.actions[ActionStopScanDeviceV2.IID] = ActionStopScanDeviceV2()
        self.actions[ActionGetScanResultV2.IID] = ActionGetScanResultV2()
        self.actions[ActionAddDeviceV2.IID] = ActionAddDeviceV2()
        self.actions[ActionRemoveDeviceV2.IID] = ActionRemoveDeviceV2()
        self.actions[ActionGetDeviceRssiV2.IID] = ActionGetDeviceRssiV2()
        self.actions[ActionAddDevicesV2.IID] = ActionAddDevicesV2()

        self.events[EventDeviceRemovedV2.IID] = EventDeviceRemovedV2()
        self.events[EventDeviceAddedV2.IID] = EventDeviceAddedV2()

    # 蓝牙Mac
    def property_ble_mac_v2(self) -> PropertyBleMacV2:
        return self.properties[PropertyBleMacV2.IID] # type: ignore[no-any-return]

    # 超时时间
    def property_time_out_v2(self) -> PropertyTimeOutV2:
        return self.properties[PropertyTimeOutV2.IID] # type: ignore[no-any-return]

    # 设备did
    def property_did_v2(self) -> PropertyDidV2:
        return self.properties[PropertyDidV2.IID] # type: ignore[no-any-return]

    # 设备类型
    def property_device_type_v2(self) -> PropertyDeviceTypeV2:
        return self.properties[PropertyDeviceTypeV2.IID] # type: ignore[no-any-return]

    # 蓝牙信号强度
    def property_rssi_v2(self) -> PropertyRssiV2:
        return self.properties[PropertyRssiV2.IID] # type: ignore[no-any-return]

    # 设备信息
    def property_device_info_c_v2(self) -> PropertyDeviceInfoCV2:
        return self.properties[PropertyDeviceInfoCV2.IID] # type: ignore[no-any-return]

    # 设备rssi
    def property_device_rssi_c_v2(self) -> PropertyDeviceRssiCV2:
        return self.properties[PropertyDeviceRssiCV2.IID] # type: ignore[no-any-return]

    # 状态码
    def property_status_code_v2(self) -> PropertyStatusCodeV2:
        return self.properties[PropertyStatusCodeV2.IID] # type: ignore[no-any-return]


    # 开启扫描设备
    def action_start_scan_device_v2(self) -> ActionStartScanDeviceV2:
        return self.actions[ActionStartScanDeviceV2.IID] # type: ignore[no-any-return]

    # 停止扫描设备
    def action_stop_scan_device_v2(self) -> ActionStopScanDeviceV2:
        return self.actions[ActionStopScanDeviceV2.IID] # type: ignore[no-any-return]

    # 读取扫描结果
    def action_get_scan_result_v2(self) -> ActionGetScanResultV2:
        return self.actions[ActionGetScanResultV2.IID] # type: ignore[no-any-return]

    # 添加设备
    def action_add_device_v2(self) -> ActionAddDeviceV2:
        return self.actions[ActionAddDeviceV2.IID] # type: ignore[no-any-return]

    # 删除设备
    def action_remove_device_v2(self) -> ActionRemoveDeviceV2:
        return self.actions[ActionRemoveDeviceV2.IID] # type: ignore[no-any-return]

    # 读取子设备rssi
    def action_get_device_rssi_v2(self) -> ActionGetDeviceRssiV2:
        return self.actions[ActionGetDeviceRssiV2.IID] # type: ignore[no-any-return]

    # 批量添加设备
    def action_add_devices_v2(self) -> ActionAddDevicesV2:
        return self.actions[ActionAddDevicesV2.IID] # type: ignore[no-any-return]


    # 设备删除
    def event_device_removed_v2(self) -> EventDeviceRemovedV2:
        return self.events[EventDeviceRemovedV2.IID] # type: ignore[no-any-return]

    # 设备添加
    def event_device_added_v2(self) -> EventDeviceAddedV2:
        return self.events[EventDeviceAddedV2.IID] # type: ignore[no-any-return]

