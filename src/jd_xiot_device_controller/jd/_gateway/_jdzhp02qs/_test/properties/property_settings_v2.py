from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_color4_v2 import PropertyColor4V2
from .property_brightness_v2 import PropertyBrightnessV2
from .property_hue_v2 import PropertyHueV2

class PropertySettingsV2Value:
    property_color4: PropertyColor4V2 = PropertyColor4V2()
    property_brightness: PropertyBrightnessV2 = PropertyBrightnessV2()
    property_hue: PropertyHueV2 = PropertyHueV2()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_color4.put_value(value[PropertyColor4V2.IID])
            self.property_brightness.put_value(value[PropertyBrightnessV2.IID])
            self.property_hue.put_value(value[PropertyHueV2.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyColor4V2.IID: self.property_color4.to_map(self.property_color4.get_value()),
            PropertyBrightnessV2.IID: self.property_brightness.get_value(),
            PropertyHueV2.IID: self.property_hue.get_value(),
        }
        return _map

# 设置
class PropertySettingsV2(PropertyController[PropertySettingsV2Value]):
    IID: int = 10
    TYPE: str = "urn:jd-spec:property:settings:00000001:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "Settings"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "设置"



    def to_map(self, value: Optional[PropertySettingsV2Value]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
