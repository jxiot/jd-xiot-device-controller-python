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
    IID: int = 3
    TYPE: str = "urn:jd-spec:property:cooking-mode:00000005:changdi:tc42w2j:1"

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
            "en-US": "Baking",
            "zh-CN": "烘焙",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Cake",
            "zh-CN": "蛋糕",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Pizza",
            "zh-CN": "披萨",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Fermentation",
            "zh-CN": "发酵",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Air Fry",
            "zh-CN": "空气炸",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Grill",
            "zh-CN": "烤肉",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Steak",
            "zh-CN": "牛排",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Re-crisp",
            "zh-CN": "复脆",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Egg Tart",
            "zh-CN": "蛋挞",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Cookie",
            "zh-CN": "曲奇",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Egg Yolk Pastry",
            "zh-CN": "蛋黄酥",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Toast",
            "zh-CN": "吐司",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Cake Roll",
            "zh-CN": "蛋糕卷",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Melted Beans",
            "zh-CN": "溶豆",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Teething Stick",
            "zh-CN": "磨牙棒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Grilled Fish",
            "zh-CN": "烤鱼",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_15))

        desc_16: Dict[str, str] = {
            "en-US": "Grilled Pork Trotters",
            "zh-CN": "烤猪蹄",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_16))

        desc_17: Dict[str, str] = {
            "en-US": "Chicken Wings",
            "zh-CN": "鸡翅",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_17))

        desc_18: Dict[str, str] = {
            "en-US": "Baked Rice",
            "zh-CN": "焗饭",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 19, description = desc_18))

        desc_19: Dict[str, str] = {
            "en-US": "Roast Chicken",
            "zh-CN": "烤整鸡",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 20, description = desc_19))

        desc_20: Dict[str, str] = {
            "en-US": "Lamb Chops",
            "zh-CN": "羊排",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 21, description = desc_20))

        desc_21: Dict[str, str] = {
            "en-US": "Dried Fruit",
            "zh-CN": "水果干",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 22, description = desc_21))

        desc_22: Dict[str, str] = {
            "en-US": "Jerky",
            "zh-CN": "肉干",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 23, description = desc_22))

        desc_23: Dict[str, str] = {
            "en-US": "Vegetable",
            "zh-CN": "蔬菜",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 24, description = desc_23))

        desc_24: Dict[str, str] = {
            "en-US": "Seafood",
            "zh-CN": "海鲜",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 25, description = desc_24))

        desc_25: Dict[str, str] = {
            "en-US": "Dough Fermentation",
            "zh-CN": "面团发酵",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 26, description = desc_25))

        desc_26: Dict[str, str] = {
            "en-US": "Yogurt",
            "zh-CN": "酸奶",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 27, description = desc_26))

        desc_27: Dict[str, str] = {
            "en-US": "Meat",
            "zh-CN": "肉类",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 28, description = desc_27))

        self.constraint_value = ValueList(value_list)


