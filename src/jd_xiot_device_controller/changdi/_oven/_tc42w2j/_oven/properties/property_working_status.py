from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 工作状态
class PropertyWorkingStatus(PropertyController[int]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:working-status:00000004:changdi:tc42w2j:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Working Status"
        self.description["zh-CN"] = "工作状态"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Standby",
            "zh-CN": "待机",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Paused",
            "zh-CN": "暂停",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Preheating",
            "zh-CN": "预热中",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Cooking",
            "zh-CN": "烹饪",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Preheated",
            "zh-CN": "预热完成",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        self.constraint_value = ValueList(value_list)


