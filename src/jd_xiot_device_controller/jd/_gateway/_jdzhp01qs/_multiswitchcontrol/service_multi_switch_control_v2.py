from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_open_all_switches_v2 import ActionOpenAllSwitchesV2
from .actions.action_close_all_switches_v2 import ActionCloseAllSwitchesV2



# 多路开关控制
class ServiceMultiSwitchControlV2(ServiceController):
    IID: int = 146
    TYPE: str = "urn:jd-spec:service:multi-switch-control:00000001:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Multi Switch Control"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "多路开关控制"


        self.actions[ActionOpenAllSwitchesV2.IID] = ActionOpenAllSwitchesV2()
        self.actions[ActionCloseAllSwitchesV2.IID] = ActionCloseAllSwitchesV2()



    # 全开
    def action_open_all_switches_v2(self) -> ActionOpenAllSwitchesV2:
        return self.actions[ActionOpenAllSwitchesV2.IID] # type: ignore[no-any-return]

    # 全关
    def action_close_all_switches_v2(self) -> ActionCloseAllSwitchesV2:
        return self.actions[ActionCloseAllSwitchesV2.IID] # type: ignore[no-any-return]


