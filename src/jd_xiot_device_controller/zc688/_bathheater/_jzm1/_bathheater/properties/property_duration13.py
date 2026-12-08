from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 换气时长
class PropertyDuration13(PropertyController[int]):
    IID: int = 13
    TYPE: str = "urn:jd-spec:property:duration:0000010a:zc688:jz-m1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Ventilation Duration"
        self.description["zh-CN"] = "换气时长"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "30 min",
            "zh-CN": "30分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 30, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "45 min",
            "zh-CN": "45分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 45, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "60 min",
            "zh-CN": "60分钟",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 60, description = desc_2))

        self.constraint_value = ValueList(value_list)


