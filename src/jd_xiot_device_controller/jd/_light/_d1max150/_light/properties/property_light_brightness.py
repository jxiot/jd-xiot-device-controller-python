from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 光环境亮度
class PropertyLightBrightness(PropertyController[int]):
    IID: int = 17
    TYPE: str = "urn:jd-spec:property:light-brightness:00060015:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Light Environment Brightness"
        self.description["zh-CN"] = "光环境亮度"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 0,
            max_ = 65535,
            step_ = 1
        )

        self.defaultValue = 30

