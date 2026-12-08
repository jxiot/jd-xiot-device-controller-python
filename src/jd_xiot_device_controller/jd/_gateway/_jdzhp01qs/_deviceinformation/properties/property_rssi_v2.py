from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# Wi-Fi信号强度
class PropertyRssiV2(PropertyController[int]):
    IID: int = 10
    TYPE: str = "urn:jd-spec:property:rssi:000019c9:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=False),
            fmt = DataFormat.INT8
        )
        self.description["en-US"] = "Wi-Fi signal strength."
        self.description["zh-CN"] = "Wi-Fi信号强度"

        self.constraint_value = ValueRange(DataFormat.INT8,
            min_ = -128,
            max_ = 127,
            step_ = 1
        )


