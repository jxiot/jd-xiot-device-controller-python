from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 光环境色温
class PropertyLightTemperature(PropertyController[int]):
    IID: int = 16
    TYPE: str = "urn:jd-spec:property:light-temperature:00050015:jd:d1-max-150:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT16
        )
        self.description["en-US"] = "Light Environment Color Temperature"
        self.description["zh-CN"] = "光环境色温"

        self.constraint_value = ValueRange(DataFormat.UINT16,
            min_ = 0,
            max_ = 65535,
            step_ = 1
        )

        self.defaultValue = 30

