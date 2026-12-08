from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 特渍洗模式
class PropertyStainWashMode(PropertyController[int]):
    IID: int = 13
    TYPE: str = "urn:jd-spec:property:stain-wash-mode:00000013:tcl:jzxy1s:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Stain Wash Mode"
        self.description["zh-CN"] = "特渍洗模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Off",
            "zh-CN": "关闭",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Sweat Stain",
            "zh-CN": "汗渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Oil Stain",
            "zh-CN": "油渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Fruit Stain",
            "zh-CN": "果渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Lipstick",
            "zh-CN": "口红",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Mixed Stain",
            "zh-CN": "混渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Milk Stain",
            "zh-CN": "奶渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Blood Stain",
            "zh-CN": "血渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Peanut Oil",
            "zh-CN": "花生油",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Chili Oil",
            "zh-CN": "辣椒油",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Carbon Black",
            "zh-CN": "炭黑",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Ketchup",
            "zh-CN": "番茄酱",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Watercolor",
            "zh-CN": "水彩",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Grass Stain",
            "zh-CN": "草渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Dragon Fruit",
            "zh-CN": "火龙果",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Mud Stain",
            "zh-CN": "泥渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_15))

        desc_16: Dict[str, str] = {
            "en-US": "Cocoa Milk",
            "zh-CN": "可可牛奶",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_16))

        desc_17: Dict[str, str] = {
            "en-US": "Foundation",
            "zh-CN": "粉底",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 19, description = desc_17))

        desc_18: Dict[str, str] = {
            "en-US": "Ink",
            "zh-CN": "墨汁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 21, description = desc_18))

        desc_19: Dict[str, str] = {
            "en-US": "Carrot Juice",
            "zh-CN": "胡萝卜汁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 23, description = desc_19))

        desc_20: Dict[str, str] = {
            "en-US": "Espresso",
            "zh-CN": "浓缩咖啡",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 24, description = desc_20))

        desc_21: Dict[str, str] = {
            "en-US": "Curry Stain",
            "zh-CN": "咖喱渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 25, description = desc_21))

        desc_22: Dict[str, str] = {
            "en-US": "Orange Juice",
            "zh-CN": "橙汁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 26, description = desc_22))

        desc_23: Dict[str, str] = {
            "en-US": "Engine Oil",
            "zh-CN": "机油",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 27, description = desc_23))

        desc_24: Dict[str, str] = {
            "en-US": "Soybean Oil",
            "zh-CN": "大豆油",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 28, description = desc_24))

        desc_25: Dict[str, str] = {
            "en-US": "Watermelon Stain",
            "zh-CN": "西瓜渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 29, description = desc_25))

        desc_26: Dict[str, str] = {
            "en-US": "Coffee Stain",
            "zh-CN": "咖啡渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 30, description = desc_26))

        desc_27: Dict[str, str] = {
            "en-US": "Tea Stain",
            "zh-CN": "茶渍",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 31, description = desc_27))

        desc_28: Dict[str, str] = {
            "en-US": "Mango Juice",
            "zh-CN": "芒果汁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 32, description = desc_28))

        desc_29: Dict[str, str] = {
            "en-US": "Domestic Red Wine",
            "zh-CN": "国内红酒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 33, description = desc_29))

        desc_30: Dict[str, str] = {
            "en-US": "Lactic Acid Bacteria Drink",
            "zh-CN": "乳酸菌饮品",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 34, description = desc_30))

        desc_31: Dict[str, str] = {
            "en-US": "Grapefruit Juice",
            "zh-CN": "柚子汁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 35, description = desc_31))

        desc_32: Dict[str, str] = {
            "en-US": "Cola",
            "zh-CN": "可乐",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 36, description = desc_32))

        desc_33: Dict[str, str] = {
            "en-US": "Mustard Sauce",
            "zh-CN": "芥末酱",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 37, description = desc_33))

        desc_34: Dict[str, str] = {
            "en-US": "Iodine",
            "zh-CN": "碘酒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 38, description = desc_34))

        desc_35: Dict[str, str] = {
            "en-US": "Beer",
            "zh-CN": "啤酒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 39, description = desc_35))

        desc_36: Dict[str, str] = {
            "en-US": "Apple Juice",
            "zh-CN": "苹果汁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 40, description = desc_36))

        desc_37: Dict[str, str] = {
            "en-US": "Orange Soda",
            "zh-CN": "橙味汽水",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 41, description = desc_37))

        desc_38: Dict[str, str] = {
            "en-US": "Fruit Puree",
            "zh-CN": "果汁泥",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 42, description = desc_38))

        desc_39: Dict[str, str] = {
            "en-US": "Sour Plum Soup",
            "zh-CN": "酸梅汤",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 43, description = desc_39))

        desc_40: Dict[str, str] = {
            "en-US": "Brown Sugar",
            "zh-CN": "红糖",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 44, description = desc_40))

        desc_41: Dict[str, str] = {
            "en-US": "Soy Sauce",
            "zh-CN": "酱油",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 45, description = desc_41))

        desc_42: Dict[str, str] = {
            "en-US": "Toothpaste",
            "zh-CN": "牙膏",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 46, description = desc_42))

        desc_43: Dict[str, str] = {
            "en-US": "Peanut Butter",
            "zh-CN": "花生酱",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 47, description = desc_43))

        desc_44: Dict[str, str] = {
            "en-US": "BBQ Sauce",
            "zh-CN": "烧烤酱",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 48, description = desc_44))

        desc_45: Dict[str, str] = {
            "en-US": "Oyster Sauce",
            "zh-CN": "蚝油",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 49, description = desc_45))

        desc_46: Dict[str, str] = {
            "en-US": "Egg",
            "zh-CN": "鸡蛋",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 50, description = desc_46))

        desc_47: Dict[str, str] = {
            "en-US": "Chocolate Milk",
            "zh-CN": "巧克力牛奶",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 51, description = desc_47))

        desc_48: Dict[str, str] = {
            "en-US": "Ice Cream",
            "zh-CN": "冰激凌",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 52, description = desc_48))

        desc_49: Dict[str, str] = {
            "en-US": "Soy Milk",
            "zh-CN": "豆浆",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 53, description = desc_49))

        desc_50: Dict[str, str] = {
            "en-US": "Imported Red Wine",
            "zh-CN": "进口红酒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 54, description = desc_50))

        desc_51: Dict[str, str] = {
            "en-US": "Strawberry Jam",
            "zh-CN": "草莓酱",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 55, description = desc_51))

        desc_52: Dict[str, str] = {
            "en-US": "Kiwifruit",
            "zh-CN": "猕猴桃",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 56, description = desc_52))

        desc_53: Dict[str, str] = {
            "en-US": "Dark Soy Sauce",
            "zh-CN": "老抽",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 57, description = desc_53))

        self.constraint_value = ValueList(value_list)


