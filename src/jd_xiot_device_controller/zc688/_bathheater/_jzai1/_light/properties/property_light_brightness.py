from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 亮度
class PropertyLightBrightness(PropertyController[int]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:light-brightness:00000102:zc688:jz-ai1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Light Brightness"
        self.description["zh-CN"] = "亮度"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "40% Brightness",
            "zh-CN": "40%亮度",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 40, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "65% Brightness",
            "zh-CN": "65%亮度",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 65, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "100% Brightness",
            "zh-CN": "100%亮度",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 100, description = desc_2))

        self.constraint_value = ValueList(value_list)


