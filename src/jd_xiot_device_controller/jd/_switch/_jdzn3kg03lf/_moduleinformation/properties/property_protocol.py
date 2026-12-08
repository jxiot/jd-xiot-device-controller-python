from typing import Optional, Dict

from xiot_core.spec.typedef.definition.property.access import Access
from xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from xiot_core.spec.typedef.definition.property.value_range import ValueRange
from xiot_core.spec.typedef.definition.property.value_list import ValueList
from xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from xiot_core.support.typedef.controller.property_controller import PropertyController



# 通信方式
class PropertyProtocol(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:protocol:00001839:jd:jdzn3kg03lf:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT32
        )
        self.description["en-US"] = "Protocol"
        self.description["zh-CN"] = "通信方式"

        self.constraint_value = ValueRange(DataFormat.UINT32,
            min_ = 0,
            max_ = 4294967295,
            step_ = 1
        )


