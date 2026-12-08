from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 滤芯剩余寿命
class PropertyFilterLeftLevel(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:filter-left-level:00001903:jd:jdznjsq01ol:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "filter-left-level"
        self.description["zh-CN"] = "滤芯剩余寿命"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 0,
            max_ = 100,
            step_ = 1
        )


