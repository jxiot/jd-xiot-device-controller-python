from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 泡茶模式
class PropertyMode(PropertyController[int]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:mode:00000008:chiarune:my-dan7009:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Mode"
        self.description["zh-CN"] = "泡茶模式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Off",
            "zh-CN": "关闭",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Baby Formula Mode",
            "temperature": "45°C",
            "zh-CN": "冲奶模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Honey Mode",
            "temperature": "55°C",
            "zh-CN": "蜂蜜模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Lemon Mode",
            "temperature": "65°C",
            "zh-CN": "柠檬模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Coffee Mode",
            "temperature": "85°C",
            "zh-CN": "咖啡模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Green Tea Mode",
            "temperature": "90°C",
            "zh-CN": "绿茶模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Boiling Water Mode",
            "temperature": "100°C",
            "zh-CN": "沸水模式",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        self.constraint_value = ValueList(value_list)


