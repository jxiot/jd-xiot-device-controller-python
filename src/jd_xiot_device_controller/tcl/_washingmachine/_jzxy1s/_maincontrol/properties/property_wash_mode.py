from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 洗涤模式
class PropertyWashMode(PropertyController[int]):
    IID: int = 3
    TYPE: str = "urn:jd-spec:property:wash-mode:00000003:tcl:jzxy1s:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Wash Mode"
        self.description["zh-CN"] = "洗涤模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Mixed",
            "zh-CN": "混合",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Quick Wash 15'",
            "zh-CN": "快洗15'",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Wool",
            "zh-CN": "羊毛",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Large Item",
            "zh-CN": "大件",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Silk",
            "zh-CN": "真丝",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Thermal Sterilization",
            "zh-CN": "热力除菌",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Drying Only",
            "zh-CN": "单烘干",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Dehydration Only",
            "zh-CN": "单脱水",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Rinse + Dehydrate",
            "zh-CN": "漂+脱",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Drum Cleaning",
            "zh-CN": "筒洗烘",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Down Jacket",
            "zh-CN": "羽绒服",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Cotton Fabric",
            "zh-CN": "棉织物",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Sportswear",
            "zh-CN": "运动服",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Shirt",
            "zh-CN": "衬衣",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Underwear",
            "zh-CN": "内衣",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Hot Air Fresh",
            "zh-CN": "热风清新",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 20, description = desc_15))

        desc_16: Dict[str, str] = {
            "en-US": "Pasteurization Sterilization",
            "zh-CN": "巴氏除菌",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 21, description = desc_16))

        desc_17: Dict[str, str] = {
            "en-US": "Sterilization & Mite Removal",
            "zh-CN": "除菌螨",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 23, description = desc_17))

        desc_18: Dict[str, str] = {
            "en-US": "Children's Clothing",
            "zh-CN": "童装",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 26, description = desc_18))

        desc_19: Dict[str, str] = {
            "en-US": "Wash & Dry 60'",
            "zh-CN": "洗烘60'",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 27, description = desc_19))

        desc_20: Dict[str, str] = {
            "en-US": "Color Protection",
            "zh-CN": "护色",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 29, description = desc_20))

        desc_21: Dict[str, str] = {
            "en-US": "Windbreaker",
            "zh-CN": "冲锋衣",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 33, description = desc_21))

        desc_22: Dict[str, str] = {
            "en-US": "AI Smart Wash",
            "zh-CN": "AI智慧洗",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 35, description = desc_22))

        desc_23: Dict[str, str] = {
            "en-US": "Plush Toy",
            "zh-CN": "毛绒玩具",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 36, description = desc_23))

        self.constraint_value = ValueList(value_list)


