from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 多路开关控制
class PropertyBatchOnOrOff(PropertyController[bool]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:batch-on-or-off:00001e2c:jd:jdzn1kg01lf:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=True, notifiable=False),
            fmt = DataFormat.BOOL
        )
        self.description["en-US"] = "Batch On or Off"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "多路开关控制"



