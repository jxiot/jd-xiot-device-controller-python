from typing import Optional, Dict

from xiot_core.spec.typedef.definition.property.access import Access
from xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from xiot_core.spec.typedef.definition.property.value_range import ValueRange
from xiot_core.spec.typedef.definition.property.value_list import ValueList
from xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from xiot_core.support.typedef.controller.property_controller import PropertyController



# 甲醛
class PropertyFormaldehydeDensity(PropertyController[float]):
    IID: int = 4
    TYPE: str = "urn:jd-spec:property:formaldehyde-density:00005700:meitai:kj900f-x99:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.FLOAT
        )
        self.description["en-US"] = "Formaldehyde"
        self.description["zh-CN"] = "甲醛"

        self.constraint_value = ValueRange(DataFormat.FLOAT,
            min_ = 0,
            max_ = 5,
            step_ = 0.01
        )


