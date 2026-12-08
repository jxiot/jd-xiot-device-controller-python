from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 取暖目标温度
class PropertyHeatingTargetTemperature(PropertyController[int]):
    IID: int = 14
    TYPE: str = "urn:jd-spec:property:heating-target-temperature:00000106:zc688:jz-ai1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Heating Target Temperature"
        self.description["zh-CN"] = "取暖目标温度"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 30,
            max_ = 45,
            step_ = 1
        )


