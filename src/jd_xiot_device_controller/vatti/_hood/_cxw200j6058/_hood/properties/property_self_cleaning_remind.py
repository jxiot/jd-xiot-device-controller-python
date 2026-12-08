from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 自清洁提醒
class PropertySelfCleaningRemind(PropertyController[bool]):
    IID: int = 4
    TYPE: str = "urn:jd-spec:property:self-cleaning-remind:00000242:vatti:cxw-200-j6058:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.BOOL
        )
        self.description["en-US"] = "Self Cleaning Remind"
        self.description["zh-CN"] = "自清洁提醒"



