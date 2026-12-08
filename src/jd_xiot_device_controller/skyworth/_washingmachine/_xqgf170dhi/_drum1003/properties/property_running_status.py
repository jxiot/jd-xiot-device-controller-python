from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 下筒运行状态
class PropertyRunningStatus(PropertyController[int]):
    IID: int = 10
    TYPE: str = "urn:jd-spec:property:running-status:00007f11:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Lower Running Status"
        self.description["zh-CN"] = "下筒运行状态"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Not Running",
            "zh-CN": "未运行",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Scheduled Execution",
            "zh-CN": "预约执行中",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Weighing",
            "zh-CN": "称重中",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Main Wash",
            "zh-CN": "主洗中",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Wash Soaking",
            "zh-CN": "洗涤浸泡",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Rinsing",
            "zh-CN": "漂洗中",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Spinning",
            "zh-CN": "脱水中",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Drying",
            "zh-CN": "烘干中",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Post-Dry Cooling",
            "zh-CN": "烘干后冷却",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Washing Complete",
            "zh-CN": "洗衣结束",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Air Fluffing",
            "zh-CN": "吹风抖散",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Waiting",
            "zh-CN": "等待中",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_11))

        self.constraint_value = ValueList(value_list)


