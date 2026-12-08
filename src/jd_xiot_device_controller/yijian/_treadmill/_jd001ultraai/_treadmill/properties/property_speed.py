from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 速度
class PropertySpeed(PropertyController[float]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:speed:00000003:yijian:jd001ultra_ai:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.FLOAT
        )
        self.description["en-US"] = "Speed"
        self.description["zh-CN"] = "速度"

        self.constraint_value = ValueRange(DataFormat.FLOAT,
            min_ = 0.8,
            max_ = 18,
            step_ = 0.1
        )


