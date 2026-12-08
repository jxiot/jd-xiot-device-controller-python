from typing import Optional, Dict

from xiot_core.spec.typedef.definition.property.access import Access
from xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from xiot_core.spec.typedef.definition.property.value_range import ValueRange
from xiot_core.spec.typedef.definition.property.value_list import ValueList
from xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from xiot_core.support.typedef.controller.property_controller import PropertyController



# 单次净水量
class PropertySingleCleanWater(PropertyController[int]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:single-clean-water:00000fd1:jd:jdznjsq01ol:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT32
        )
        self.description["en-US"] = "Single Clean Water"
        self.description["zh-CN"] = "单次净水量"

        self.constraint_value = ValueRange(DataFormat.UINT32,
            min_ = 0,
            max_ = 1000000,
            step_ = 1
        )


