from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 烹饪模式
class PropertyMode(PropertyController[int]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:mode:00000008:changdi:cd7002:1"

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
            "en-US": "DIY",
            "zh-CN": "自定义模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Kneading",
            "zh-CN": "和面",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Beating/Whipping",
            "zh-CN": "打发",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Stirring/Blending",
            "zh-CN": "搅拌",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Shredding/Slicing",
            "zh-CN": "切丝切片",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Meat Grinding",
            "zh-CN": "绞肉",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Pasta Making",
            "zh-CN": "压面",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Juicing/Ice Crushing",
            "zh-CN": "果汁/碎冰",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Dough Rising",
            "zh-CN": "发酵面团",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Melting Chocolate",
            "zh-CN": "融化巧克力",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Swiss Meringue",
            "zh-CN": "瑞士蛋白霜",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Italian Meringue",
            "zh-CN": "意式蛋白霜",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Candied Fruits",
            "zh-CN": "糖渍水果",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "One-Pot Cooking",
            "zh-CN": "一锅煮",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Rich Soup",
            "zh-CN": "有料靓汤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Slow Stewing",
            "zh-CN": "精炖慢煮",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_15))

        desc_16: Dict[str, str] = {
            "en-US": "Recipe Mode",
            "zh-CN": "食谱运行模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 19, description = desc_16))

        desc_17: Dict[str, str] = {
            "en-US": "Boil Water",
            "zh-CN": "烧水",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 21, description = desc_17))

        self.constraint_value = ValueList(value_list)


