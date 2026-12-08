from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 倒计时设置
class PropertyAlarmTime(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:alarm-time:00000004:zssjwsm:in4905whr:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT32
        )
        self.description["en-US"] = "Alarm Time"
        self.description["zh-CN"] = "倒计时设置"

        self.constraint_value = ValueRange(DataFormat.UINT32,
            min_ = 0,
            max_ = 86400,
            step_ = 1
        )


