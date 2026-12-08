from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 洗衣模式
class PropertyWashMode(PropertyController[int]):
    IID: int = 4
    TYPE: str = "urn:jd-spec:property:wash-mode:00007f0e:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=True, notifiable=False),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Wash Mode"
        self.description["zh-CN"] = "洗衣模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Baby Care Wash",
            "zh-CN": "护婴洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Underwear Wash",
            "zh-CN": "内衣洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Anti-Mite Wash",
            "zh-CN": "除螨洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Smart Wash",
            "zh-CN": "智能洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Quick 15'",
            "zh-CN": "极速15'",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Bulky Wash",
            "zh-CN": "大件洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Outdoor Wear",
            "zh-CN": "户外服",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Down Jacket",
            "zh-CN": "羽绒服",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Delicate Wash",
            "zh-CN": "护衣洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Wool Wash",
            "zh-CN": "羊毛洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Rinse + Spin",
            "zh-CN": "漂+脱",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Spin Only",
            "zh-CN": "单脱水",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Drum Self-Clean",
            "zh-CN": "筒自洁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Dry Only",
            "zh-CN": "单烘干",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Wash & Dry 60'",
            "zh-CN": "洗烘60'",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Air Wash",
            "zh-CN": "空气洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_15))

        self.constraint_value = ValueList(value_list)


