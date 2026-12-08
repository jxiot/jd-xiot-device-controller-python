from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 饮品模式
class PropertyBeverageMode(PropertyController[int]):
    IID: int = 13
    TYPE: str = "urn:jd-spec:property:beverage-mode:00000013:kaxfree:sa03d:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Beverage Mode"
        self.description["zh-CN"] = "饮品模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Espresso",
            "zh-CN": "意式浓缩",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Ristretto",
            "zh-CN": "芮斯崔朵",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Lungo",
            "zh-CN": "意式长萃",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Americano",
            "zh-CN": "美式咖啡",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Fine Americano",
            "zh-CN": "精萃美式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Latte",
            "zh-CN": "拿铁咖啡",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Cappuccino",
            "zh-CN": "卡布奇诺",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Flat White",
            "zh-CN": "澳白",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Milk Foam",
            "zh-CN": "奶沫",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Macchiato",
            "zh-CN": "意式玛琪雅朵",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Iced Americano",
            "zh-CN": "冰美式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Iced Latte",
            "zh-CN": "冰拿铁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Iced Cappuccino",
            "zh-CN": "冰卡布奇诺",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Drinking Water",
            "zh-CN": "饮用水",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Cold Brew Americano",
            "zh-CN": "冷萃美式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Cold Brew Latte",
            "zh-CN": "冷萃拿铁",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_15))

        desc_16: Dict[str, str] = {
            "en-US": "Cold Brew Cappuccino",
            "zh-CN": "冷萃卡布奇诺",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_16))

        desc_17: Dict[str, str] = {
            "en-US": "Cold Brew Coffee",
            "zh-CN": "冷萃咖啡",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_17))

        self.constraint_value = ValueList(value_list)


