from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_rule_name_v2 import PropertyRuleNameV2
from .property_rule_id_v2 import PropertyRuleIdV2
from .property_rule_enable_v2 import PropertyRuleEnableV2
from .property_rule_content_v2 import PropertyRuleContentV2
from .property_content_formatter_v2 import PropertyContentFormatterV2
from .property_roomid_v2 import PropertyRoomidV2
from .property_r_description_v2 import PropertyRDescriptionV2
from .property_scene_display_config_v2 import PropertySceneDisplayConfigV2

class PropertyRuleInfoC19V2Value:
    property_rule_name: PropertyRuleNameV2 = PropertyRuleNameV2()
    property_rule_id: PropertyRuleIdV2 = PropertyRuleIdV2()
    property_rule_enable: PropertyRuleEnableV2 = PropertyRuleEnableV2()
    property_rule_content: PropertyRuleContentV2 = PropertyRuleContentV2()
    property_content_formatter: PropertyContentFormatterV2 = PropertyContentFormatterV2()
    property_roomid: PropertyRoomidV2 = PropertyRoomidV2()
    property_r_description: PropertyRDescriptionV2 = PropertyRDescriptionV2()
    property_scene_display_config: PropertySceneDisplayConfigV2 = PropertySceneDisplayConfigV2()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_rule_name.put_value(value[PropertyRuleNameV2.IID])
            self.property_rule_id.put_value(value[PropertyRuleIdV2.IID])
            self.property_rule_enable.put_value(value[PropertyRuleEnableV2.IID])
            self.property_rule_content.put_value(value[PropertyRuleContentV2.IID])
            self.property_content_formatter.put_value(value[PropertyContentFormatterV2.IID])
            self.property_roomid.put_value(value[PropertyRoomidV2.IID])
            self.property_r_description.put_value(value[PropertyRDescriptionV2.IID])
            self.property_scene_display_config.put_value(value[PropertySceneDisplayConfigV2.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyRuleNameV2.IID: self.property_rule_name.get_value(),
            PropertyRuleIdV2.IID: self.property_rule_id.get_value(),
            PropertyRuleEnableV2.IID: self.property_rule_enable.get_value(),
            PropertyRuleContentV2.IID: self.property_rule_content.get_value(),
            PropertyContentFormatterV2.IID: self.property_content_formatter.get_value(),
            PropertyRoomidV2.IID: self.property_roomid.get_value(),
            PropertyRDescriptionV2.IID: self.property_r_description.get_value(),
            PropertySceneDisplayConfigV2.IID: self.property_scene_display_config.get_value(),
        }
        return _map

# 规则信息V2
class PropertyRuleInfoC19V2(PropertyController[PropertyRuleInfoC19V2Value]):
    IID: int = 19
    TYPE: str = "urn:jd-spec:property:rule-info-c:00001c3b:jd:jdzhp02qs:2"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "rule-info-c-v2"
        self.description["zh-CN"] = "规则信息V2"



    def to_map(self, value: Optional[PropertyRuleInfoC19V2Value]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
