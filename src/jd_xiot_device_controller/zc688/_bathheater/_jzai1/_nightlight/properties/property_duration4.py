from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 人感人在时长
class PropertyDuration4(PropertyController[int]):
    IID: int = 4
    TYPE: str = "urn:jd-spec:property:duration:00000001:zc688:jz-ai1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Night Light Human Sensor Presence Duration"
        self.description["zh-CN"] = "人感人在时长"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "0 seconds (Immediately)",
            "zh-CN": "0秒（立刻）",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "15 seconds",
            "zh-CN": "15秒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 15, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "30 seconds",
            "zh-CN": "30秒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 30, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "60 seconds",
            "zh-CN": "60秒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 60, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "120 seconds",
            "zh-CN": "120秒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 120, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "300 seconds",
            "zh-CN": "300秒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 300, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "600 seconds",
            "zh-CN": "600秒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 600, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "1800 seconds",
            "zh-CN": "1800秒",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 1800, description = desc_7))

        self.constraint_value = ValueList(value_list)


