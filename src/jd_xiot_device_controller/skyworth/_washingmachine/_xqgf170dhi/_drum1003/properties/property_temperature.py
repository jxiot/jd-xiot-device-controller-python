from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 下筒设定温度
class PropertyTemperature(PropertyController[int]):
    IID: int = 6
    TYPE: str = "urn:jd-spec:property:temperature:00000020:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Lower Temperature"
        self.description["zh-CN"] = "下筒设定温度"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Normal Temperature",
            "zh-CN": "常温",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "30℃",
            "zh-CN": "30℃",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 30, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "40℃",
            "zh-CN": "40℃",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 40, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "60℃",
            "zh-CN": "60℃",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 60, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "95℃",
            "zh-CN": "95℃",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 95, description = desc_4))

        self.constraint_value = ValueList(value_list)


