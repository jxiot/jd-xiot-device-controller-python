from typing import Optional, Dict

from xiot_core.spec.typedef.definition.property.access import Access
from xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from xiot_core.spec.typedef.definition.property.value_range import ValueRange
from xiot_core.spec.typedef.definition.property.value_list import ValueList
from xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from xiot_core.support.typedef.controller.property_controller import PropertyController



# 学习模式休息时间
class PropertyStudyModeNapDuration(PropertyController[int]):
    IID: int = 13
    TYPE: str = "urn:jd:property:study-mode-nap-duration:00000000:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Study Mode Nap Duration"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "学习模式休息时间"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 1,
            max_ = 60,
            step_ = 1
        )


