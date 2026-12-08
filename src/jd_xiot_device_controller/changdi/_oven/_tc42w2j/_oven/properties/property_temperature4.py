from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 上腔设置温度
class PropertyTemperature4(PropertyController[int]):
    IID: int = 4
    TYPE: str = "urn:jd-spec:property:temperature:00000006:changdi:tc42w2j:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Upper Chamber Temperature"
        self.description["zh-CN"] = "上腔设置温度"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 25,
            max_ = 230,
            step_ = 1
        )


