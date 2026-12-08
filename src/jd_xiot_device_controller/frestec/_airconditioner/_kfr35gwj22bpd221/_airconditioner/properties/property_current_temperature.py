from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 当前温度
class PropertyCurrentTemperature(PropertyController[int]):
    IID: int = 13
    TYPE: str = "urn:jd-spec:property:current-temperature:00010fba:frestec:kfr-35gw-j22bpd22-1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.INT8
        )
        self.description["en-US"] = "Current Temperature"
        self.description["zh-CN"] = "当前温度"

        self.constraint_value = ValueRange(DataFormat.INT8,
            min_ = -30,
            max_ = 100,
            step_ = 1
        )


