from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 按摩部位
class PropertyMassageArea(PropertyController[int]):
    IID: int = 11
    TYPE: str = "urn:jd-spec:property:massage-area:00007f0a:irest:a3250:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Massage Area"
        self.description["zh-CN"] = "按摩部位"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Spot Focus",
            "zh-CN": "定点",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Partial Area",
            "zh-CN": "局部",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Full Body",
            "zh-CN": "全身",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Upper Body",
            "zh-CN": "上半身",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Lower Body",
            "zh-CN": "下半身",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_4))

        self.constraint_value = ValueList(value_list)


