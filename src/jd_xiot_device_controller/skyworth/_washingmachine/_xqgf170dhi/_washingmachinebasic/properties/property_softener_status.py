from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 柔顺剂状态
class PropertySoftenerStatus(PropertyController[int]):
    IID: int = 6
    TYPE: str = "urn:jd-spec:property:softener-status:00007f08:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Fabric Softener Status"
        self.description["zh-CN"] = "柔顺剂状态"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Normal",
            "zh-CN": "正常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Low Fluid",
            "zh-CN": "缺液",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        self.constraint_value = ValueList(value_list)


