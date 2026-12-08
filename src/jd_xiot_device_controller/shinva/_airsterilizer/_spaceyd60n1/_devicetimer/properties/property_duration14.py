from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 定时5消毒时长
class PropertyDuration14(PropertyController[int]):
    IID: int = 14
    TYPE: str = "urn:jd-spec:property:duration:0000106d:shinva:space-y-d60-n1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT32
        )
        self.description["en-US"] = "Time 5 Sterilization Duration"
        self.description["zh-CN"] = "定时5消毒时长"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "30min",
            "zh-CN": "30分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT32, raw_value = 30, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "60min",
            "zh-CN": "60分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT32, raw_value = 60, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "120min",
            "zh-CN": "120分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT32, raw_value = 120, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "240min",
            "zh-CN": "240分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT32, raw_value = 240, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "360min",
            "zh-CN": "360分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT32, raw_value = 360, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "480min",
            "zh-CN": "480分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT32, raw_value = 480, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "720min",
            "zh-CN": "720分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT32, raw_value = 720, description = desc_6))

        self.constraint_value = ValueList(value_list)


