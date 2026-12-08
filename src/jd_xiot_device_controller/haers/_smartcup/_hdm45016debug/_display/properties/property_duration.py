from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 熄屏时长
class PropertyDuration(PropertyController[int]):
    IID: int = 3
    TYPE: str = "urn:jd-spec:property:duration:00000003:haers:hdm_450_16_debug:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=False),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Screen Off Duration"
        self.description["zh-CN"] = "熄屏时长"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 5,
            max_ = 60,
            step_ = 1
        )


