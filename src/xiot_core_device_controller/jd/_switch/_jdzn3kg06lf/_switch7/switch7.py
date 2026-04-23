from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.switch_on import SwitchOn
from .actions.switch_off import SwitchOff
from .actions.delete_easylink import DeleteEasylink
from .actions.start_easylink import StartEasylink

from .events.switched_on import SwitchedOn
from .events.switched_off import SwitchedOff

from .properties.on import On
from .properties.name import Name
from .properties.key_relay_coupling import KeyRelayCoupling
from .properties.power_on_state import PowerOnState

# 中开关
class Switch7(ServiceController):
    IID: int = 7
    TYPE: str = "urn:jd-spec:service:switch:00000002:jd:jdzn3kg06lf:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Middle Switch"
        self.description["zh-CN"] = "中开关"

        self.properties[On.IID] = On()
        self.properties[Name.IID] = Name()
        self.properties[KeyRelayCoupling.IID] = KeyRelayCoupling()
        self.properties[PowerOnState.IID] = PowerOnState()

        self.actions[SwitchOn.IID] = SwitchOn()
        self.actions[SwitchOff.IID] = SwitchOff()
        self.actions[DeleteEasylink.IID] = DeleteEasylink()
        self.actions[StartEasylink.IID] = StartEasylink()

        self.events[SwitchedOn.IID] = SwitchedOn()
        self.events[SwitchedOff.IID] = SwitchedOff()

    # 开关
    def on_(self) -> On:
        return self.properties[On.IID] # type: ignore[no-any-return]

    # 名称
    def name_(self) -> Name:
        return self.properties[Name.IID] # type: ignore[no-any-return]

    # 按键继电器耦合
    def key_relay_coupling_(self) -> KeyRelayCoupling:
        return self.properties[KeyRelayCoupling.IID] # type: ignore[no-any-return]

    # 上电开启
    def power_on_state_(self) -> PowerOnState:
        return self.properties[PowerOnState.IID] # type: ignore[no-any-return]


    # 打开开关
    def switch_on_(self) -> SwitchOn:
        return self.actions[SwitchOn.IID] # type: ignore[no-any-return]

    # 关闭开关
    def switch_off_(self) -> SwitchOff:
        return self.actions[SwitchOff.IID] # type: ignore[no-any-return]

    # 删除爽连
    def delete_easylink_(self) -> DeleteEasylink:
        return self.actions[DeleteEasylink.IID] # type: ignore[no-any-return]

    # 打开爽连
    def start_easylink_(self) -> StartEasylink:
        return self.actions[StartEasylink.IID] # type: ignore[no-any-return]


    # 开关打开了
    def switched_on_(self) -> SwitchedOn:
        return self.events[SwitchedOn.IID] # type: ignore[no-any-return]

    # 开关关闭了
    def switched_off_(self) -> SwitchedOff:
        return self.events[SwitchedOff.IID] # type: ignore[no-any-return]

