from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 烘干程度
class PropertyDryLevel(PropertyController[int]):
    IID: int = 8
    TYPE: str = "urn:jd-spec:property:dry-level:00000008:tcl:jzxy1s:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Dry Level"
        self.description["zh-CN"] = "烘干程度"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Extra Dry",
            "zh-CN": "储藏",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Standard Dry",
            "zh-CN": "即穿",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Slightly Dry",
            "zh-CN": "熨烫",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "fangzhou",
            "zh-CN": "防皱",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "diwen",
            "zh-CN": "低温",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "buhonggan",
            "zh-CN": "不烘干",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "dingshi",
            "zh-CN": "定时",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        self.constraint_value = ValueList(value_list)


