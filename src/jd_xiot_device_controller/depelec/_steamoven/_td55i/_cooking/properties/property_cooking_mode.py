from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 烹饪模式
class PropertyCookingMode(PropertyController[int]):
    IID: int = 9
    TYPE: str = "urn:jd-spec:property:cooking-mode:0000000b:depelec:td55i:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Cooking Mode"
        self.description["zh-CN"] = "烹饪模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Off Mode",
            "zh-CN": "无模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Steam-Assisted Roast",
            "zh-CN": "加湿烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "High-Temp Steam",
            "zh-CN": "高温蒸",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Normal Steam",
            "zh-CN": "普通蒸",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Defrost",
            "zh-CN": "解冻",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Fast Grill",
            "zh-CN": "快烧烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Convection Roast",
            "zh-CN": "风扇烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Convection Bake",
            "zh-CN": "烘焙烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Slow Grill",
            "zh-CN": "慢烧烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Fermentation",
            "zh-CN": "发酵",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Sanitization",
            "zh-CN": "保洁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Keep Warm",
            "zh-CN": "保温",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Descaling",
            "zh-CN": "除垢",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Air-Fry Roast",
            "zh-CN": "风焙烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Grilled up and down",
            "zh-CN": "焙烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Pan-Fry",
            "zh-CN": "煎烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_15))

        desc_16: Dict[str, str] = {
            "en-US": "Air Fry",
            "zh-CN": "空气炸",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_16))

        desc_17: Dict[str, str] = {
            "en-US": "Steam Roast",
            "zh-CN": "蒸汽烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_17))

        desc_18: Dict[str, str] = {
            "en-US": "Reheat",
            "zh-CN": "复热",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 19, description = desc_18))

        desc_19: Dict[str, str] = {
            "en-US": "Clean",
            "zh-CN": "清洁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 20, description = desc_19))

        desc_20: Dict[str, str] = {
            "en-US": "Dry",
            "zh-CN": "烘干",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 21, description = desc_20))

        desc_21: Dict[str, str] = {
            "en-US": "Nourishing Stew",
            "zh-CN": "炖煮",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 23, description = desc_21))

        desc_22: Dict[str, str] = {
            "en-US": "Steam + Roast Combo",
            "zh-CN": "蒸烤同烹",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 24, description = desc_22))

        desc_23: Dict[str, str] = {
            "en-US": "Skewer Grill",
            "zh-CN": "串烤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 25, description = desc_23))

        self.constraint_value = ValueList(value_list)


