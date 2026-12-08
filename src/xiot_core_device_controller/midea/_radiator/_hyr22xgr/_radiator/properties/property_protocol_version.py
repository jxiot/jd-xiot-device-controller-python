from typing import Optional, Dict

from xiot_core.spec.typedef.definition.property.access import Access
from xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from xiot_core.spec.typedef.definition.property.value_range import ValueRange
from xiot_core.spec.typedef.definition.property.value_list import ValueList
from xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from xiot_core.support.typedef.controller.property_controller import PropertyController



# 协议版本号
class PropertyProtocolVersion(PropertyController[int]):
    IID: int = 12
    TYPE: str = "urn:jd-spec:property:protocol-version:00000012:midea:hyr22xgr:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Protocol Version"
        self.description["zh-CN"] = "协议版本号"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 0,
            max_ = 255,
            step_ = 1
        )


