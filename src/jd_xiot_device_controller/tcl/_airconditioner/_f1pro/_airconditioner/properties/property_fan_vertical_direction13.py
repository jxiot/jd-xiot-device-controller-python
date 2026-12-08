from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 上下风向
class PropertyFanVerticalDirection13(PropertyController[int]):
    IID: int = 13
    TYPE: str = "urn:jd-spec:property:fan-vertical-direction:00000007:tcl:f1-pro:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Vertical Direction"
        self.description["zh-CN"] = "上下风向"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "上下送风",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "上送风",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "下送风",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "停摆风",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "上定格",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "偏上定格",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "上下中定格",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "偏下定格",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "下定格",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_8))

        self.constraint_value = ValueList(value_list)


