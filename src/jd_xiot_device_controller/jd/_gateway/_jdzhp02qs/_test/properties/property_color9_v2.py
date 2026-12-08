from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_brightness_v2 import PropertyBrightnessV2
from .property_hue_v2 import PropertyHueV2
from .property_saturation_v2 import PropertySaturationV2
from .property_color_temperature_v2 import PropertyColorTemperatureV2

class PropertyColor9V2Value:
    property_brightness: PropertyBrightnessV2 = PropertyBrightnessV2()
    property_hue: PropertyHueV2 = PropertyHueV2()
    property_saturation: PropertySaturationV2 = PropertySaturationV2()
    property_color_temperature: PropertyColorTemperatureV2 = PropertyColorTemperatureV2()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_brightness.put_value(value[PropertyBrightnessV2.IID])
            self.property_hue.put_value(value[PropertyHueV2.IID])
            self.property_saturation.put_value(value[PropertySaturationV2.IID])
            self.property_color_temperature.put_value(value[PropertyColorTemperatureV2.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyBrightnessV2.IID: self.property_brightness.get_value(),
            PropertyHueV2.IID: self.property_hue.get_value(),
            PropertySaturationV2.IID: self.property_saturation.get_value(),
            PropertyColorTemperatureV2.IID: self.property_color_temperature.get_value(),
        }
        return _map

# 颜色
class PropertyColor9V2(PropertyController[PropertyColor9V2Value]):
    IID: int = 9
    TYPE: str = "urn:jd-spec:property:color:00000001:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=True, notifiable=True),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "YUV"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "颜色"



    def to_map(self, value: Optional[PropertyColor9V2Value]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
