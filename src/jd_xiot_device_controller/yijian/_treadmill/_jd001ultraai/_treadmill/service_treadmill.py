from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_start import ActionStart
from .actions.action_pause import ActionPause
from .actions.action_stop import ActionStop


from .properties.property_status import PropertyStatus
from .properties.property_speed import PropertySpeed
from .properties.property_incline import PropertyIncline

# 跑步机
class ServiceTreadmill(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:treadmill:00000001:yijian:jd001ultra_ai:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Treadmil"
        self.description["zh-CN"] = "跑步机"

        self.properties[PropertyStatus.IID] = PropertyStatus()
        self.properties[PropertySpeed.IID] = PropertySpeed()
        self.properties[PropertyIncline.IID] = PropertyIncline()

        self.actions[ActionStart.IID] = ActionStart()
        self.actions[ActionPause.IID] = ActionPause()
        self.actions[ActionStop.IID] = ActionStop()


    # 工作状态
    def property_status(self) -> PropertyStatus:
        return self.properties[PropertyStatus.IID] # type: ignore[no-any-return]

    # 速度
    def property_speed(self) -> PropertySpeed:
        return self.properties[PropertySpeed.IID] # type: ignore[no-any-return]

    # 坡度
    def property_incline(self) -> PropertyIncline:
        return self.properties[PropertyIncline.IID] # type: ignore[no-any-return]


    # 启动
    def action_start(self) -> ActionStart:
        return self.actions[ActionStart.IID] # type: ignore[no-any-return]

    # 暂停
    def action_pause(self) -> ActionPause:
        return self.actions[ActionPause.IID] # type: ignore[no-any-return]

    # 停止
    def action_stop(self) -> ActionStop:
        return self.actions[ActionStop.IID] # type: ignore[no-any-return]


