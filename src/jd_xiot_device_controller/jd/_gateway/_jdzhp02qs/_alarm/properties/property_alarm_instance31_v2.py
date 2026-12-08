from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_time_v2 import PropertyTimeV2
from .property_on_v2 import PropertyOnV2
from .property_enabled_v2 import PropertyEnabledV2
from .property_mode4_v2 import PropertyMode4V2
from .property_mode5_v2 import PropertyMode5V2
from .property_used_v2 import PropertyUsedV2

class PropertyAlarmInstance31V2Value:
    property_time: PropertyTimeV2 = PropertyTimeV2()
    property_on: PropertyOnV2 = PropertyOnV2()
    property_enabled: PropertyEnabledV2 = PropertyEnabledV2()
    property_mode4: PropertyMode4V2 = PropertyMode4V2()
    property_mode5: PropertyMode5V2 = PropertyMode5V2()
    property_used: PropertyUsedV2 = PropertyUsedV2()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_time.put_value(value[PropertyTimeV2.IID])
            self.property_on.put_value(value[PropertyOnV2.IID])
            self.property_enabled.put_value(value[PropertyEnabledV2.IID])
            self.property_mode4.put_value(value[PropertyMode4V2.IID])
            self.property_mode5.put_value(value[PropertyMode5V2.IID])
            self.property_used.put_value(value[PropertyUsedV2.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyTimeV2.IID: self.property_time.get_value(),
            PropertyOnV2.IID: self.property_on.get_value(),
            PropertyEnabledV2.IID: self.property_enabled.get_value(),
            PropertyMode4V2.IID: self.property_mode4.get_value(),
            PropertyMode5V2.IID: self.property_mode5.get_value(),
            PropertyUsedV2.IID: self.property_used.get_value(),
        }
        return _map

# 闹钟22
class PropertyAlarmInstance31V2(PropertyController[PropertyAlarmInstance31V2Value]):
    IID: int = 31
    TYPE: str = "urn:jd-spec:property:alarm-instance:00000fc0:jd:jdzhp02qs:2"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "Alarm22"
        self.description["zh-CN"] = "闹钟22"



    def to_map(self, value: Optional[PropertyAlarmInstance31V2Value]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
