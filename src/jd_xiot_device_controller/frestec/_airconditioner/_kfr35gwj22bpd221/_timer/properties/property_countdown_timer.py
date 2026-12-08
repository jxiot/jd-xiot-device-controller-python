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
from .property_countdown import PropertyCountdown

class PropertyCountdownTimerValue:
    property_time: PropertyTime = PropertyTime()
    property_on: PropertyOn = PropertyOn()
    property_enabled: PropertyEnabled = PropertyEnabled()
    property_countdown: PropertyCountdown = PropertyCountdown()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_time.put_value(value[PropertyTime.IID])
            self.property_on.put_value(value[PropertyOn.IID])
            self.property_enabled.put_value(value[PropertyEnabled.IID])
            self.property_countdown.put_value(value[PropertyCountdown.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyTime.IID: self.property_time.get_value(),
            PropertyOn.IID: self.property_on.get_value(),
            PropertyEnabled.IID: self.property_enabled.get_value(),
            PropertyCountdown.IID: self.property_countdown.get_value(),
        }
        return _map

# 倒计时器
class PropertyCountdownTimer(PropertyController[PropertyCountdownTimerValue]):
    IID: int = 100
    TYPE: str = "urn:jd-spec:property:countdown-timer:00000fc0:frestec:kfr-35gw-j22bpd22-1:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "CountdownTimer"
        self.description["zh-CN"] = "倒计时器"



    def to_map(self, value: Optional[PropertyCountdownTimerValue]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
