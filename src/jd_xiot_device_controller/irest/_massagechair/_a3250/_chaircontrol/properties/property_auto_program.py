from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 自动程序模式
class PropertyAutoProgram(PropertyController[int]):
    IID: int = 17
    TYPE: str = "urn:jd-spec:property:auto-program:00007f0e:irest:a3250:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Auto Program Mode"
        self.description["zh-CN"] = "自动程序模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "No Mode",
            "zh-CN": "无模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Zero Gravity Relaxation",
            "zh-CN": "零压舒展",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Chinese Tuina",
            "zh-CN": "中式推拿",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Fatigue Recovery",
            "zh-CN": "疲劳恢复",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Wave Gently Knead",
            "zh-CN": "海浪轻揉",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Thai Stretching",
            "zh-CN": "泰式拉筋",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Shoulder & Neck Care",
            "zh-CN": "肩颈护理",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Back Care",
            "zh-CN": "背部护理",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Hip & Leg Beauty",
            "zh-CN": "提臀美腿",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Waist Care",
            "zh-CN": "腰部护理",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Leg & Foot Relief",
            "zh-CN": "腿足舒缓",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Family Wellness",
            "zh-CN": "天伦养生",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Executive Stress Relief",
            "zh-CN": "总裁释压",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Queen's Body Shaping",
            "zh-CN": "女王纤体",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Office Worker Exclusive",
            "zh-CN": "白领专享",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Otaku Recharge",
            "zh-CN": "御宅充电",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_15))

        desc_16: Dict[str, str] = {
            "en-US": "Vigor Awakening",
            "zh-CN": "元气唤醒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_16))

        desc_17: Dict[str, str] = {
            "en-US": "Midday Nap",
            "zh-CN": "午间小憩",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_17))

        desc_18: Dict[str, str] = {
            "en-US": "Meridian Relaxation",
            "zh-CN": "舒筋活络",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_18))

        desc_19: Dict[str, str] = {
            "en-US": "Sports Assistance",
            "zh-CN": "运动辅助",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 19, description = desc_19))

        desc_20: Dict[str, str] = {
            "en-US": "Sleep Support",
            "zh-CN": "安神助眠",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 20, description = desc_20))

        self.constraint_value = ValueList(value_list)


