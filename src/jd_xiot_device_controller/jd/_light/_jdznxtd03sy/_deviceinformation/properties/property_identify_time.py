from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 设备定位时间
class PropertyIdentifyTime(PropertyController[int]):
    IID: int = 5
    TYPE: str = "urn:jd-spec:property:identify-time:00000fd0:jd:jdznxtd03sy:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Identify Time"
        self.description["zh-CN"] = "设备定位时间"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 1,
            max_ = 255,
            step_ = 1
        )


