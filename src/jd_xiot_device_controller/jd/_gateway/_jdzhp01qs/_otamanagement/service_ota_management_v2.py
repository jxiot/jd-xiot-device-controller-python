from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_upgrade_firmware_v2 import ActionUpgradeFirmwareV2

from .events.event_firmware_upgrade_succeeded_v2 import EventFirmwareUpgradeSucceededV2
from .events.event_firmware_upgrade_failed_v2 import EventFirmwareUpgradeFailedV2
from .events.event_firmware_upgrade_progress_v2 import EventFirmwareUpgradeProgressV2

from .properties.property_protocol_v2 import PropertyProtocolV2
from .properties.property_progress_v2 import PropertyProgressV2
from .properties.property_md5_v2 import PropertyMd5V2
from .properties.property_sha256_v2 import PropertySha256V2
from .properties.property_firmware_revision_v2 import PropertyFirmwareRevisionV2
from .properties.property_firmware_url_v2 import PropertyFirmwareUrlV2
from .properties.property_firmware_info_c_v2 import PropertyFirmwareInfoCV2
from .properties.property_code_v2 import PropertyCodeV2
from .properties.property_firmware_type_v2 import PropertyFirmwareTypeV2
from .properties.property_file_size_v2 import PropertyFileSizeV2
from .properties.property_did_v2 import PropertyDidV2

# ota管理服务
class ServiceOtaManagementV2(ServiceController):
    IID: int = 5
    TYPE: str = "urn:jd-spec:service:ota-management:00000e75:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "ota-management"
        self.description["zh-CN"] = "ota管理服务"

        self.properties[PropertyProtocolV2.IID] = PropertyProtocolV2()
        self.properties[PropertyProgressV2.IID] = PropertyProgressV2()
        self.properties[PropertyMd5V2.IID] = PropertyMd5V2()
        self.properties[PropertySha256V2.IID] = PropertySha256V2()
        self.properties[PropertyFirmwareRevisionV2.IID] = PropertyFirmwareRevisionV2()
        self.properties[PropertyFirmwareUrlV2.IID] = PropertyFirmwareUrlV2()
        self.properties[PropertyFirmwareInfoCV2.IID] = PropertyFirmwareInfoCV2()
        self.properties[PropertyCodeV2.IID] = PropertyCodeV2()
        self.properties[PropertyFirmwareTypeV2.IID] = PropertyFirmwareTypeV2()
        self.properties[PropertyFileSizeV2.IID] = PropertyFileSizeV2()
        self.properties[PropertyDidV2.IID] = PropertyDidV2()

        self.actions[ActionUpgradeFirmwareV2.IID] = ActionUpgradeFirmwareV2()

        self.events[EventFirmwareUpgradeSucceededV2.IID] = EventFirmwareUpgradeSucceededV2()
        self.events[EventFirmwareUpgradeFailedV2.IID] = EventFirmwareUpgradeFailedV2()
        self.events[EventFirmwareUpgradeProgressV2.IID] = EventFirmwareUpgradeProgressV2()

    # 通信方式
    def property_protocol_v2(self) -> PropertyProtocolV2:
        return self.properties[PropertyProtocolV2.IID] # type: ignore[no-any-return]

    # 进度
    def property_progress_v2(self) -> PropertyProgressV2:
        return self.properties[PropertyProgressV2.IID] # type: ignore[no-any-return]

    # md5
    def property_md5_v2(self) -> PropertyMd5V2:
        return self.properties[PropertyMd5V2.IID] # type: ignore[no-any-return]

    # sha256
    def property_sha256_v2(self) -> PropertySha256V2:
        return self.properties[PropertySha256V2.IID] # type: ignore[no-any-return]

    # 固件版本
    def property_firmware_revision_v2(self) -> PropertyFirmwareRevisionV2:
        return self.properties[PropertyFirmwareRevisionV2.IID] # type: ignore[no-any-return]

    # 固件地址
    def property_firmware_url_v2(self) -> PropertyFirmwareUrlV2:
        return self.properties[PropertyFirmwareUrlV2.IID] # type: ignore[no-any-return]

    # 固件信息
    def property_firmware_info_c_v2(self) -> PropertyFirmwareInfoCV2:
        return self.properties[PropertyFirmwareInfoCV2.IID] # type: ignore[no-any-return]

    # 回复码
    def property_code_v2(self) -> PropertyCodeV2:
        return self.properties[PropertyCodeV2.IID] # type: ignore[no-any-return]

    # 固件类型
    def property_firmware_type_v2(self) -> PropertyFirmwareTypeV2:
        return self.properties[PropertyFirmwareTypeV2.IID] # type: ignore[no-any-return]

    # 文件大小
    def property_file_size_v2(self) -> PropertyFileSizeV2:
        return self.properties[PropertyFileSizeV2.IID] # type: ignore[no-any-return]

    # 设备did
    def property_did_v2(self) -> PropertyDidV2:
        return self.properties[PropertyDidV2.IID] # type: ignore[no-any-return]


    # 升级固件
    def action_upgrade_firmware_v2(self) -> ActionUpgradeFirmwareV2:
        return self.actions[ActionUpgradeFirmwareV2.IID] # type: ignore[no-any-return]


    # 升级固件成功
    def event_firmware_upgrade_succeeded_v2(self) -> EventFirmwareUpgradeSucceededV2:
        return self.events[EventFirmwareUpgradeSucceededV2.IID] # type: ignore[no-any-return]

    # 固件升级失败
    def event_firmware_upgrade_failed_v2(self) -> EventFirmwareUpgradeFailedV2:
        return self.events[EventFirmwareUpgradeFailedV2.IID] # type: ignore[no-any-return]

    # 固件升级进度上报
    def event_firmware_upgrade_progress_v2(self) -> EventFirmwareUpgradeProgressV2:
        return self.events[EventFirmwareUpgradeProgressV2.IID] # type: ignore[no-any-return]

