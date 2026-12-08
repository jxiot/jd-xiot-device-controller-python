from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 定时躺平剩余时间
class PropertyFixedDurationTimerRemaining(PropertyController[int]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:fixed-duration-timer-remaining:00000016:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Timed lie flat remaining time"
        self.description["zh-CN"] = "定时躺平剩余时间"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 0,
            max_ = 90,
            step_ = 1
        )


