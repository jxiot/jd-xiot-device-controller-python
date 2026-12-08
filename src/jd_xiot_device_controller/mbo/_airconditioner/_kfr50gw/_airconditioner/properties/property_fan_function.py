from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 机型功能
class PropertyFanFunction(PropertyController[int]):
    IID: int = 19
    TYPE: str = "urn:jd-spec:property:fan-function:00001ff0:mbo:kfr-50gw:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Fan Function"
        self.description["zh-CN"] = "机型功能"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 0,
            max_ = 128,
            step_ = 1
        )


