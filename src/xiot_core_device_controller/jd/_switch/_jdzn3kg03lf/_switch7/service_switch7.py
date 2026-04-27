from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_switch_on import ActionSwitchOn
from .actions.action_switch_off import ActionSwitchOff
from .actions.action_delete_easylink import ActionDeleteEasylink
from .actions.action_start_easylink import ActionStartEasylink

from .events.event_switched_on import EventSwitchedOn
from .events.event_switched_off import EventSwitchedOff

from .properties.property_on import PropertyOn
from .properties.property_name import PropertyName
from .properties.property_key_relay_coupling import PropertyKeyRelayCoupling
from .properties.property_power_on_state import PropertyPowerOnState

# 中开关
class ServiceSwitch7(ServiceController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:service:switch:00000002:jd:jdzn3kg03lf:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Middle Switch"
        self.description["zh-CN"] = "中开关"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyName.IID] = PropertyName()
        self.properties[PropertyKeyRelayCoupling.IID] = PropertyKeyRelayCoupling()
        self.properties[PropertyPowerOnState.IID] = PropertyPowerOnState()

        self.actions[ActionSwitchOn.IID] = ActionSwitchOn()
        self.actions[ActionSwitchOff.IID] = ActionSwitchOff()
        self.actions[ActionDeleteEasylink.IID] = ActionDeleteEasylink()
        self.actions[ActionStartEasylink.IID] = ActionStartEasylink()

        self.events[EventSwitchedOn.IID] = EventSwitchedOn()
        self.events[EventSwitchedOff.IID] = EventSwitchedOff()

    # 开关
    def property_on_(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 名称
    def property_name_(self) -> PropertyName:
        return self.properties[PropertyName.IID] # type: ignore[no-any-return]

    # 按键继电器耦合
    def property_key_relay_coupling_(self) -> PropertyKeyRelayCoupling:
        return self.properties[PropertyKeyRelayCoupling.IID] # type: ignore[no-any-return]

    # 上电开启
    def property_power_on_state_(self) -> PropertyPowerOnState:
        return self.properties[PropertyPowerOnState.IID] # type: ignore[no-any-return]


    # 打开开关
    def action_switch_on_(self) -> ActionSwitchOn:
        return self.actions[ActionSwitchOn.IID] # type: ignore[no-any-return]

    # 关闭开关
    def action_switch_off_(self) -> ActionSwitchOff:
        return self.actions[ActionSwitchOff.IID] # type: ignore[no-any-return]

    # 删除爽连
    def action_delete_easylink_(self) -> ActionDeleteEasylink:
        return self.actions[ActionDeleteEasylink.IID] # type: ignore[no-any-return]

    # 打开爽连
    def action_start_easylink_(self) -> ActionStartEasylink:
        return self.actions[ActionStartEasylink.IID] # type: ignore[no-any-return]


    # 开关打开了
    def event_switched_on_(self) -> EventSwitchedOn:
        return self.events[EventSwitchedOn.IID] # type: ignore[no-any-return]

    # 开关关闭了
    def event_switched_off_(self) -> EventSwitchedOff:
        return self.events[EventSwitchedOff.IID] # type: ignore[no-any-return]

