from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 人感夜灯时长
class PropertyHumanSensingDuration(PropertyController[int]):
    IID: int = 8
    TYPE: str = "urn:jd-spec:property:human-sensing-duration:00000012:l001038640:ro:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Human Sensing Duration"
        self.description["zh-CN"] = "人感夜灯时长"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 30,
            max_ = 300,
            step_ = 30
        )


