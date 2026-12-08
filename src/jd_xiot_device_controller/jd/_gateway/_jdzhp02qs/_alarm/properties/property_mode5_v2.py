from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 闹钟模式
class PropertyMode5V2(PropertyController[int]):
    IID: int = 5
    TYPE: str = "urn:jd-spec:property:mode:00000007:jd:jdzhp02qs:2"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Mode"
        self.description["zh-CN"] = "闹钟模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Fixed-time Alarm",
            "zh-CN": "定时闹钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Interval Alarm",
            "zh-CN": "间隔闹钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_1))

        self.constraint_value = ValueList(value_list)


