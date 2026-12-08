from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 电子秤温度
class PropertyTemperature(PropertyController[int]):
    IID: int = 6
    TYPE: str = "urn:jd-spec:property:temperature:00000013:zssjwsm:in4905whr:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=False),
            fmt = DataFormat.INT8
        )
        self.description["en-US"] = "Scale Temperature"
        self.description["zh-CN"] = "电子秤温度"

        self.constraint_value = ValueRange(DataFormat.INT8,
            min_ = -10,
            max_ = 50,
            step_ = 1
        )


