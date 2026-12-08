from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 下筒设定脱水转速
class PropertySpinSpeed(PropertyController[int]):
    IID: int = 8
    TYPE: str = "urn:jd-spec:property:spin-speed:00007f10:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Lower Spin Speed"
        self.description["zh-CN"] = "下筒设定脱水转速"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "0",
            "zh-CN": "0",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "400",
            "zh-CN": "400",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 400, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "600",
            "zh-CN": "600",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 600, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "800",
            "zh-CN": "800",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 800, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "1000",
            "zh-CN": "1000",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 1000, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "1200",
            "zh-CN": "1200",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT16, raw_value = 1200, description = desc_5))

        self.constraint_value = ValueList(value_list)


