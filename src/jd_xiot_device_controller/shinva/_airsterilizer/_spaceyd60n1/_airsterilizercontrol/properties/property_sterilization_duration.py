from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 临时消毒
class PropertySterilizationDuration(PropertyController[int]):
    IID: int = 6
    TYPE: str = "urn:jd-spec:property:sterilization-duration:00000006:shinva:space-y-d60-n1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Temporary Sterilization"
        self.description["zh-CN"] = "临时消毒"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Off",
            "zh-CN": "关闭",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Level 1",
            "zh-CN": "1档",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Level 2",
            "zh-CN": "2档",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Level 3",
            "zh-CN": "3档",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Level 4",
            "zh-CN": "4档",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Level 5",
            "zh-CN": "5档",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 5, description = desc_5))

        self.constraint_value = ValueList(value_list)


