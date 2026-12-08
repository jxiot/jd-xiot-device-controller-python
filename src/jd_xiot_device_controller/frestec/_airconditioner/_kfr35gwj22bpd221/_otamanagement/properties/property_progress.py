from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 进度
class PropertyProgress(PropertyController[int]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:progress:00001c26:frestec:kfr-35gw-j22bpd22-1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "progress"
        self.description["zh-CN"] = "进度"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 1,
            max_ = 100,
            step_ = 1
        )


