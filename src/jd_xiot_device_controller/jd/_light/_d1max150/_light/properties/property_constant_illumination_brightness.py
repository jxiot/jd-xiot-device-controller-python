from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 恒照度
class PropertyConstantIlluminationBrightness(PropertyController[int]):
    IID: int = 12
    TYPE: str = "urn:jd-spec:property:constant-illumination-brightness:00001015:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Constant Illumination Brightness"
        self.description["zh-CN"] = "恒照度"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 800,
            max_ = 2000,
            step_ = 100
        )

        self.defaultValue = 800

