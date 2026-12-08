from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 文件大小
class PropertyFileSize(PropertyController[int]):
    IID: int = 10
    TYPE: str = "urn:jd-spec:property:file-size:00001c29:frestec:kfr-72lw_j11bpd11-1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.UINT32
        )
        self.description["en-US"] = "file-size"
        self.description["zh-CN"] = "文件大小"

        self.constraint_value = ValueRange(DataFormat.UINT32,
            min_ = 1,
            max_ = 1000000000,
            step_ = 1
        )


