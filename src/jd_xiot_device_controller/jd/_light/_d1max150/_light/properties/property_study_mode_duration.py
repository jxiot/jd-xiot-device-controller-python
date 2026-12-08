from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 学习模式时间
class PropertyStudyModeDuration(PropertyController[int]):
    IID: int = 14
    TYPE: str = "urn:jd-spec:property:study-mode-duration:00300015:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Study Mode Duration"
        self.description["zh-CN"] = "学习模式时间"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 1,
            max_ = 60,
            step_ = 1
        )

        self.defaultValue = 30

