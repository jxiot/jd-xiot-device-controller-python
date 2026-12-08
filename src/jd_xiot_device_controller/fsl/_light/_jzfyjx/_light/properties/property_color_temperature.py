from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 色温
class PropertyColorTemperature(PropertyController[int]):
    IID: int = 3
    TYPE: str = "urn:jd-spec:property:color-temperature:00000019:fsl:jz_fy_jx:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Color Temperature"
        self.description["zh-CN"] = "色温"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "warm yellow light",
            "zh-CN": "暖色光",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 3000, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "warm white light",
            "zh-CN": "暖白光",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 4500, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Positive white light",
            "zh-CN": "正白光",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 6500, description = desc_2))

        self.constraint_value = ValueList(value_list)


