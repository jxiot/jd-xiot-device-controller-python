from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_time import PropertyTime
from .property_on import PropertyOn
from .property_enabled import PropertyEnabled

class PropertyTimer123Value:
    property_time: PropertyTime = PropertyTime()
    property_on: PropertyOn = PropertyOn()
    property_enabled: PropertyEnabled = PropertyEnabled()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_time.put_value(value[PropertyTime.IID])
            self.property_on.put_value(value[PropertyOn.IID])
            self.property_enabled.put_value(value[PropertyEnabled.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyTime.IID: self.property_time.get_value(),
            PropertyOn.IID: self.property_on.get_value(),
            PropertyEnabled.IID: self.property_enabled.get_value(),
        }
        return _map

# 定时器14
class PropertyTimer123(PropertyController[PropertyTimer123Value]):
    IID: int = 23
    TYPE: str = "urn:jd-spec:property:timer1:00000fc0:frestec:kfr-72lw_j11bpd11-1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "Timer14"
        self.description["zh-CN"] = "定时器14"



    def to_map(self, value: Optional[PropertyTimer123Value]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
