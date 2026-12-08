from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 色度
class PropertyHueV2(PropertyController[int]):
    IID: int = 6
    TYPE: str = "urn:jd-spec:property:hue:00000001:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "HUE"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "色度"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 0,
            max_ = 360,
            step_ = 1
        )


