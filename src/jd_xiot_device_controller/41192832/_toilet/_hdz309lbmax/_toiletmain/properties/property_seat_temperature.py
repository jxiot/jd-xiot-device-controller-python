from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 座温
class PropertySeatTemperature(PropertyController[int]):
    IID: int = 19
    TYPE: str = "urn:jd-spec:property:seat-temperature:00000022:41192832:hdz309lb-max:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Seat Temperature"
        self.description["zh-CN"] = "座温"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 1,
            max_ = 4,
            step_ = 1
        )


