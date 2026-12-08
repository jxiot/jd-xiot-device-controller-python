from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 柔风
class PropertyFanVerticalDirection15(PropertyController[int]):
    IID: int = 15
    TYPE: str = "urn:jd-spec:property:fan-vertical-direction:00000007:tcl:f1-pro:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Soft Wind"
        self.description["zh-CN"] = "柔风"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "关闭",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "开启",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "左区柔风",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "",
            "zh-CN": "右区柔风",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_3))

        self.constraint_value = ValueList(value_list)


