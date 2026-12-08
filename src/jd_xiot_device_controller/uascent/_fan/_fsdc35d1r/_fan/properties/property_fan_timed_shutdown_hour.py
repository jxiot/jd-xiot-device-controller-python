from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



#  定时关机（小时）
class PropertyFanTimedShutdownHour(PropertyController[int]):
    IID: int = 65
    TYPE: str = "urn:user-spec:property:fan-timed-shutdown-hour:0000000e:uascent:fs-dc35d1r:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Fan timed shutdown hour"
        self.description["zh-CN"] = " 定时关机（小时）"

        self.constraint_value = ValueRange(DataFormat.UINT8,
            min_ = 0,
            max_ = 9,
            step_ = 1
        )


