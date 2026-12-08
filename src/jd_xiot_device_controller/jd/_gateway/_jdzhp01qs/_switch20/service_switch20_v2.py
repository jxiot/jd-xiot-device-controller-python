from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_start_easylink_v2 import ActionStartEasylinkV2
from .actions.action_delete_easylink_v2 import ActionDeleteEasylinkV2


from .properties.property_on_v2 import PropertyOnV2
from .properties.property_name_v2 import PropertyNameV2
from .properties.property_enable_v2 import PropertyEnableV2
from .properties.property_power_on_state_v2 import PropertyPowerOnStateV2

# 开关 3
class ServiceSwitch20V2(ServiceController):
    IID: int = 20
    TYPE: str = "urn:jd-spec:service:switch:00000002:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Switch 3"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "开关 3"

        self.properties[PropertyOnV2.IID] = PropertyOnV2()
        self.properties[PropertyNameV2.IID] = PropertyNameV2()
        self.properties[PropertyEnableV2.IID] = PropertyEnableV2()
        self.properties[PropertyPowerOnStateV2.IID] = PropertyPowerOnStateV2()

        self.actions[ActionStartEasylinkV2.IID] = ActionStartEasylinkV2()
        self.actions[ActionDeleteEasylinkV2.IID] = ActionDeleteEasylinkV2()


    # 开关
    def property_on_v2(self) -> PropertyOnV2:
        return self.properties[PropertyOnV2.IID] # type: ignore[no-any-return]

    # 名称
    def property_name_v2(self) -> PropertyNameV2:
        return self.properties[PropertyNameV2.IID] # type: ignore[no-any-return]

    # 启用
    def property_enable_v2(self) -> PropertyEnableV2:
        return self.properties[PropertyEnableV2.IID] # type: ignore[no-any-return]

    # 上电开启
    def property_power_on_state_v2(self) -> PropertyPowerOnStateV2:
        return self.properties[PropertyPowerOnStateV2.IID] # type: ignore[no-any-return]


    # 打开爽连
    def action_start_easylink_v2(self) -> ActionStartEasylinkV2:
        return self.actions[ActionStartEasylinkV2.IID] # type: ignore[no-any-return]

    # 删除爽连
    def action_delete_easylink_v2(self) -> ActionDeleteEasylinkV2:
        return self.actions[ActionDeleteEasylinkV2.IID] # type: ignore[no-any-return]


