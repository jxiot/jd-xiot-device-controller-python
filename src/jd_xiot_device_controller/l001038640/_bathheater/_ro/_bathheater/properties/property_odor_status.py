from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 异味状态
class PropertyOdorStatus(PropertyController[int]):
    IID: int = 23
    TYPE: str = "urn:jd-spec:property:odor-status:5b37dc5e:jd:ro:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.INT8
        )
        self.description["en-US"] = "Odor Status"
        self.description["zh-CN"] = "异味状态"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "NO Odor",
            "zh-CN": "无异味",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.INT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Odor",
            "zh-CN": "有异味",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.INT8, raw_value = 1, description = desc_1))

        self.constraint_value = ValueList(value_list)


