from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_protocol_v2 import PropertyProtocolV2
from .property_md5_v2 import PropertyMd5V2
from .property_sha256_v2 import PropertySha256V2
from .property_firmware_url_v2 import PropertyFirmwareUrlV2
from .property_firmware_type_v2 import PropertyFirmwareTypeV2
from .property_file_size_v2 import PropertyFileSizeV2
from .property_firmware_revision_v2 import PropertyFirmwareRevisionV2

class PropertyFirmwareInfoCV2Value:
    property_protocol: PropertyProtocolV2 = PropertyProtocolV2()
    property_md5: PropertyMd5V2 = PropertyMd5V2()
    property_sha256: PropertySha256V2 = PropertySha256V2()
    property_firmware_url: PropertyFirmwareUrlV2 = PropertyFirmwareUrlV2()
    property_firmware_type: PropertyFirmwareTypeV2 = PropertyFirmwareTypeV2()
    property_file_size: PropertyFileSizeV2 = PropertyFileSizeV2()
    property_firmware_revision: PropertyFirmwareRevisionV2 = PropertyFirmwareRevisionV2()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_protocol.put_value(value[PropertyProtocolV2.IID])
            self.property_md5.put_value(value[PropertyMd5V2.IID])
            self.property_sha256.put_value(value[PropertySha256V2.IID])
            self.property_firmware_url.put_value(value[PropertyFirmwareUrlV2.IID])
            self.property_firmware_type.put_value(value[PropertyFirmwareTypeV2.IID])
            self.property_file_size.put_value(value[PropertyFileSizeV2.IID])
            self.property_firmware_revision.put_value(value[PropertyFirmwareRevisionV2.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyProtocolV2.IID: self.property_protocol.get_value(),
            PropertyMd5V2.IID: self.property_md5.get_value(),
            PropertySha256V2.IID: self.property_sha256.get_value(),
            PropertyFirmwareUrlV2.IID: self.property_firmware_url.get_value(),
            PropertyFirmwareTypeV2.IID: self.property_firmware_type.get_value(),
            PropertyFileSizeV2.IID: self.property_file_size.get_value(),
            PropertyFirmwareRevisionV2.IID: self.property_firmware_revision.get_value(),
        }
        return _map

# 固件信息
class PropertyFirmwareInfoCV2(PropertyController[PropertyFirmwareInfoCV2Value]):
    IID: int = 7
    TYPE: str = "urn:jd-spec:property:firmware-info-c:00001c27:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "firmware-info-c"
        self.description["zh-CN"] = "固件信息"



    def to_map(self, value: Optional[PropertyFirmwareInfoCV2Value]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
