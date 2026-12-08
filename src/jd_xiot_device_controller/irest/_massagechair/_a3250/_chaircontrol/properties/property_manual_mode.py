from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 手动模式
class PropertyManualMode(PropertyController[int]):
    IID: int = 10
    TYPE: str = "urn:jd-spec:property:manual-mode:00007f09:irest:a3250:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Manual Mode"
        self.description["zh-CN"] = "手动模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "No Mode",
            "zh-CN": "无模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Stopped",
            "zh-CN": "停止",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Knead 1",
            "zh-CN": "揉捏1",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Knead 2",
            "zh-CN": "揉捏2",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Knead 3",
            "zh-CN": "揉捏3",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Knead 4",
            "zh-CN": "揉捏4",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Tapping 1",
            "zh-CN": "拍打1",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Tapping 2",
            "zh-CN": "拍打2",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Knead-Tap 1",
            "zh-CN": "揉拍1",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Knead-Tap 2",
            "zh-CN": "揉拍2",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Knead-Tap 3",
            "zh-CN": "揉拍3",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Knead-Tap 4",
            "zh-CN": "揉拍4",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Acupressure 1",
            "zh-CN": "指压1",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Acupressure 2",
            "zh-CN": "指压2",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Shoulder Grab 1",
            "zh-CN": "肩部提抓1",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Shoulder Grab 2",
            "zh-CN": "肩部提抓2",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_15))

        desc_16: Dict[str, str] = {
            "en-US": "Shoulder Grab 3",
            "zh-CN": "肩部提抓3",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_16))

        desc_17: Dict[str, str] = {
            "en-US": "Shoulder Grab 4",
            "zh-CN": "肩部提抓4",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_17))

        desc_18: Dict[str, str] = {
            "en-US": "4D Mode 1",
            "zh-CN": "4D1",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_18))

        desc_19: Dict[str, str] = {
            "en-US": "4D Mode 2",
            "zh-CN": "4D2",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 19, description = desc_19))

        desc_20: Dict[str, str] = {
            "en-US": "4D Mode 3",
            "zh-CN": "4D3",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 20, description = desc_20))

        desc_21: Dict[str, str] = {
            "en-US": "4D Mode 4",
            "zh-CN": "4D4",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 21, description = desc_21))

        self.constraint_value = ValueList(value_list)


