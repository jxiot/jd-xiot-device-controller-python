from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 室内温度
class PropertyTemperature(PropertyController[int]):
    IID: int = 22
    TYPE: str = "urn:bluetooth-spec:property:temperature:00002a6e:l001038640:ro:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.INT16
        )
        self.description["en-US"] = "Temperature"
        self.description["zh-CN"] = "室内温度"

        self.constraint_value = ValueRange(DataFormat.INT16,
            min_ = 0,
            max_ = 50,
            step_ = 1
        )


