from typing import Optional, Dict

from xiot_core.spec.typedef.definition.property.access import Access
from xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from xiot_core.spec.typedef.definition.property.value_range import ValueRange
from xiot_core.spec.typedef.definition.property.value_list import ValueList
from xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from xiot_core.support.typedef.controller.property_controller import PropertyController



# 是否干烧故障
class PropertyDryBurningFault(PropertyController[bool]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:dry-burning-fault:0000000f:deerma:awh1286:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.BOOL
        )
        self.description["en-US"] = "Dry-burning Fault"
        self.description["zh-CN"] = "是否干烧故障"



