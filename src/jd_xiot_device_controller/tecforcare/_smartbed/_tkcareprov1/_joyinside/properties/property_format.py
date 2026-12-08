from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 格式
class PropertyFormat(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:format:000005aa:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.INT8
        )
        self.description["en-US"] = "Format"
        self.description["zh-CN"] = "格式"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "PCM URL",
            "zh-CN": "PCM URL",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.INT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Base64 PCM Audio",
            "zh-CN": "Base64 PCM Audio",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.INT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "TEXT",
            "zh-CN": "播放文本",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.INT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "MP3 URL",
            "zh-CN": "MP3 URL",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.INT8, raw_value = 3, description = desc_3))

        self.constraint_value = ValueList(value_list)


