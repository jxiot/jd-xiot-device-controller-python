from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_backrest_adjustment import ActionBackrestAdjustment
from .actions.action_bed_tilt_adjustment import ActionBedTiltAdjustment
from .actions.action_leg_adjustment import ActionLegAdjustment
from .actions.action_stop_all import ActionStopAll
from .actions.action_bed_adjustment import ActionBedAdjustment


from .properties.property_adjustment7 import PropertyAdjustment7
from .properties.property_adjustment8 import PropertyAdjustment8
from .properties.property_mattress_mode import PropertyMattressMode

# 床垫
class ServiceMattress(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:mattress:00007801:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Mattress"
        self.description["zh-CN"] = "床垫"

        self.properties[PropertyAdjustment7.IID] = PropertyAdjustment7()
        self.properties[PropertyAdjustment8.IID] = PropertyAdjustment8()
        self.properties[PropertyMattressMode.IID] = PropertyMattressMode()

        self.actions[ActionBackrestAdjustment.IID] = ActionBackrestAdjustment()
        self.actions[ActionBedTiltAdjustment.IID] = ActionBedTiltAdjustment()
        self.actions[ActionLegAdjustment.IID] = ActionLegAdjustment()
        self.actions[ActionStopAll.IID] = ActionStopAll()
        self.actions[ActionBedAdjustment.IID] = ActionBedAdjustment()


    # 方向调节
    def property_adjustment7(self) -> PropertyAdjustment7:
        return self.properties[PropertyAdjustment7.IID] # type: ignore[no-any-return]

    # 倾斜调节
    def property_adjustment8(self) -> PropertyAdjustment8:
        return self.properties[PropertyAdjustment8.IID] # type: ignore[no-any-return]

    # 模式
    def property_mattress_mode(self) -> PropertyMattressMode:
        return self.properties[PropertyMattressMode.IID] # type: ignore[no-any-return]


    # 背部调节
    def action_backrest_adjustment(self) -> ActionBackrestAdjustment:
        return self.actions[ActionBackrestAdjustment.IID] # type: ignore[no-any-return]

    # 床体倾斜调节
    def action_bed_tilt_adjustment(self) -> ActionBedTiltAdjustment:
        return self.actions[ActionBedTiltAdjustment.IID] # type: ignore[no-any-return]

    # 腿部调节
    def action_leg_adjustment(self) -> ActionLegAdjustment:
        return self.actions[ActionLegAdjustment.IID] # type: ignore[no-any-return]

    # 全部停止
    def action_stop_all(self) -> ActionStopAll:
        return self.actions[ActionStopAll.IID] # type: ignore[no-any-return]

    # 床体调节
    def action_bed_adjustment(self) -> ActionBedAdjustment:
        return self.actions[ActionBedAdjustment.IID] # type: ignore[no-any-return]


