from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 用电量
class PropertyElectricityConsumption(PropertyController[float]):
    IID: int = 15
    TYPE: str = "urn:jd:property:electricity-consumption:082202a0:vanward:a6prox:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.FLOAT
        )
        self.description["en-US"] = "Electricity Consumption"
        self.description["zh-CN"] = "用电量"

        self.constraint_value = ValueRange(DataFormat.FLOAT,
            min_ = 0,
            max_ = 100,
            step_ = 0.1
        )


