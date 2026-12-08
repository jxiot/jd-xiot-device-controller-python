from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 目标摆风角度
class PropertySwingAngleSetting(PropertyController[int]):
    IID: int = 9
    TYPE: str = "urn:jd-spec:property:swing-angle-setting:0000000b:l001038640:ro:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Swing Angle Setting"
        self.description["zh-CN"] = "目标摆风角度"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "60°",
            "zh-CN": "60°",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 60, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "75°",
            "zh-CN": "75°",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 75, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "90°",
            "zh-CN": "90°",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 90, description = desc_2))

        self.constraint_value = ValueList(value_list)


