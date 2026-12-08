from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 加水量
class PropertyWaterVolume(PropertyController[int]):
    IID: int = 4
    TYPE: str = "urn:jd-spec:property:water-volume:0000c804:chiarune:my-dan7009b:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Water Volume"
        self.description["zh-CN"] = "加水量"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "300ml",
            "zh-CN": "300ml",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 300, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "500ml",
            "zh-CN": "500ml",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 500, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "999ml",
            "zh-CN": "999ml",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 999, description = desc_2))

        self.constraint_value = ValueList(value_list)


