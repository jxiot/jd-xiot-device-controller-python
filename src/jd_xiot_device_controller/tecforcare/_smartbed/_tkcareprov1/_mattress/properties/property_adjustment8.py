from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 倾斜调节
class PropertyAdjustment8(PropertyController[int]):
    IID: int = 8
    TYPE: str = "urn:jd-spec:property:adjustment:0001000a:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Tilt Adjustment"
        self.description["zh-CN"] = "倾斜调节"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Stop",
            "zh-CN": "停止",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Forward",
            "zh-CN": "正向",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Reverse",
            "zh-CN": "反向",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Forward Slightly",
            "zh-CN": "正向一点",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Reverse Slightly",
            "zh-CN": "反向一点",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_4))

        self.constraint_value = ValueList(value_list)


