from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 心跳间隔
class PropertyHeartbeatIntertval(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:heartbeat-intertval:00000fca:fszckj008:zc2336033-02:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Heartbeat Intertval"
        self.description["zh-CN"] = "心跳间隔"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 1,
            max_ = 65535,
            step_ = 1
        )

        self.defaultValue = 300

