from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_rule_name import PropertyRuleName
from .property_rule_id import PropertyRuleId
from .property_rule_enable import PropertyRuleEnable
from .property_rule_content import PropertyRuleContent
from .property_content_formatter import PropertyContentFormatter
from .property_roomid import PropertyRoomid
from .property_r_description import PropertyRDescription
from .property_scene_display_config_v2 import PropertySceneDisplayConfigV2

class PropertyRuleInfoC19V2Value:
    property_rule_name: PropertyRuleName = PropertyRuleName()
    property_rule_id: PropertyRuleId = PropertyRuleId()
    property_rule_enable: PropertyRuleEnable = PropertyRuleEnable()
    property_rule_content: PropertyRuleContent = PropertyRuleContent()
    property_content_formatter: PropertyContentFormatter = PropertyContentFormatter()
    property_roomid: PropertyRoomid = PropertyRoomid()
    property_r_description: PropertyRDescription = PropertyRDescription()
    property_scene_display_config: PropertySceneDisplayConfigV2 = PropertySceneDisplayConfigV2()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_rule_name.put_value(value[PropertyRuleName.IID])
            self.property_rule_id.put_value(value[PropertyRuleId.IID])
            self.property_rule_enable.put_value(value[PropertyRuleEnable.IID])
            self.property_rule_content.put_value(value[PropertyRuleContent.IID])
            self.property_content_formatter.put_value(value[PropertyContentFormatter.IID])
            self.property_roomid.put_value(value[PropertyRoomid.IID])
            self.property_r_description.put_value(value[PropertyRDescription.IID])
            self.property_scene_display_config.put_value(value[PropertySceneDisplayConfigV2.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyRuleName.IID: self.property_rule_name.get_value(),
            PropertyRuleId.IID: self.property_rule_id.get_value(),
            PropertyRuleEnable.IID: self.property_rule_enable.get_value(),
            PropertyRuleContent.IID: self.property_rule_content.get_value(),
            PropertyContentFormatter.IID: self.property_content_formatter.get_value(),
            PropertyRoomid.IID: self.property_roomid.get_value(),
            PropertyRDescription.IID: self.property_r_description.get_value(),
            PropertySceneDisplayConfigV2.IID: self.property_scene_display_config.get_value(),
        }
        return _map

# 规则信息V2
class PropertyRuleInfoC19V2(PropertyController[PropertyRuleInfoC19V2Value]):
    IID: int = 19
    TYPE: str = "urn:jd-spec:property:rule-info-c:00001c3b:jd:jdzhp01qs:2"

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
