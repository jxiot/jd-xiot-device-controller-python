from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 当前水温温度
class PropertyCurrentWaterTemperature(PropertyController[int]):
    IID: int = 4
    TYPE: str = "urn:jd-spec:property:current-water-temperature:00000fc0:41192832:hzwb9100-p01gd:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.INT8
        )
        self.description["en-US"] = "Current Water Temperature"
        self.description["zh-CN"] = "当前水温温度"

        self.constraint_value = ValueRange(DataFormat.INT8,
            min_ = -9,
            max_ = 75,
            step_ = 1
        )


