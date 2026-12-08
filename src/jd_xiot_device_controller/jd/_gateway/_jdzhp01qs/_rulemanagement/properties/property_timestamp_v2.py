from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 时间戳
class PropertyTimestampV2(PropertyController[int]):
    IID: int = 8
    TYPE: str = "urn:jd-spec:property:timestamp:000016a9:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.UINT32
        )
        self.description["en-US"] = "Timestamp"
        self.description["zh-CN"] = "时间戳"

        self.constraint_value = ValueRange(DataFormat.UINT32,
            min_ = 0,
            max_ = 4294967295,
            step_ = 1
        )


