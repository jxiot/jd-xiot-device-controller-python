from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 称重重量
class PropertyWeight(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:weight:00000021:changdi:cd7002:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.INT16
        )
        self.description["en-US"] = "Weight"
        self.description["zh-CN"] = "称重重量"

        self.constraint_value = ValueRange(DataFormat.INT16,
            min_ = -5300,
            max_ = 10000,
            step_ = 1
        )


