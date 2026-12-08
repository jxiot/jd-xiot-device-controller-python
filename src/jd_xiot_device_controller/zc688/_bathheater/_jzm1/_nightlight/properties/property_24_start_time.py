from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 人感开始时间
class Property24StartTime(PropertyController[int]):
    IID: int = 5
    TYPE: str = "urn:jd-spec:property:24-start-time:00000001:zc688:jz-m1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Night Light Human Sensor Start Time"
        self.description["zh-CN"] = "人感开始时间"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 0,
            max_ = 1439,
            step_ = 1
        )


