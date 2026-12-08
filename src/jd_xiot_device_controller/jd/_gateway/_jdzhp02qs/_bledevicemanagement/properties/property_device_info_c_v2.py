from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_did_v2 import PropertyDidV2
from .property_device_type_v2 import PropertyDeviceTypeV2
from .property_rssi_v2 import PropertyRssiV2

class PropertyDeviceInfoCV2Value:
    property_did: PropertyDidV2 = PropertyDidV2()
    property_device_type: PropertyDeviceTypeV2 = PropertyDeviceTypeV2()
    property_rssi: PropertyRssiV2 = PropertyRssiV2()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_did.put_value(value[PropertyDidV2.IID])
            self.property_device_type.put_value(value[PropertyDeviceTypeV2.IID])
            self.property_rssi.put_value(value[PropertyRssiV2.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyDidV2.IID: self.property_did.get_value(),
            PropertyDeviceTypeV2.IID: self.property_device_type.get_value(),
            PropertyRssiV2.IID: self.property_rssi.get_value(),
        }
        return _map

# 设备信息
class PropertyDeviceInfoCV2(PropertyController[PropertyDeviceInfoCV2Value]):
    IID: int = 6
    TYPE: str = "urn:jd-spec:property:device-info-c:00001c2f:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "device-info-c"
        self.description["zh-CN"] = "设备信息"



    def to_map(self, value: Optional[PropertyDeviceInfoCV2Value]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
