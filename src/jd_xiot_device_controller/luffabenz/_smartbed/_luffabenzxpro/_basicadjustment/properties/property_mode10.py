from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 模式收藏
class PropertyMode10(PropertyController[int]):
    IID: int = 10
    TYPE: str = "urn:jd-spec:property:mode:00000007:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Mode Save"
        self.description["zh-CN"] = "模式收藏"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Movie Mode",
            "zh-CN": "观影",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Snore Intervention",
            "zh-CN": "鼾声干预",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Relaxation",
            "zh-CN": "休闲",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Zero Pressure",
            "zh-CN": "零压力",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Yoga",
            "zh-CN": "瑜伽",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Read",
            "zh-CN": "阅读",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_5))

        self.constraint_value = ValueList(value_list)


