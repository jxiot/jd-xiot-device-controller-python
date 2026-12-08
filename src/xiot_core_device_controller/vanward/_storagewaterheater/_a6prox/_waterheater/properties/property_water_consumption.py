from typing import Optional, Dict

from xiot_core.spec.typedef.definition.property.access import Access
from xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from xiot_core.spec.typedef.definition.property.value_range import ValueRange
from xiot_core.spec.typedef.definition.property.value_list import ValueList
from xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from xiot_core.support.typedef.controller.property_controller import PropertyController



# 用水量
class PropertyWaterConsumption(PropertyController[float]):
    IID: int = 16
    TYPE: str = "urn:jd-spec:property:water-consumption:73fbc360:vanward:a6prox:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.FLOAT
        )
        self.description["en-US"] = "Water Consumption"
        self.description["zh-CN"] = "用水量"

        self.constraint_value = ValueRange(DataFormat.FLOAT,
            min_ = 0,
            max_ = 1000,
            step_ = 0.1
        )


