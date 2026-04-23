from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.toggle import Toggle


from .properties.on import On
from .properties.brightness import Brightness
from .properties.color_temperature import ColorTemperature
from .properties.name import Name

# 灯
class Light(ServiceController):
    IID: int = 2
    TYPE: str = "urn:jd-spec:service:light:000007df:jd:jdznxtd02sy:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Light"
        self.description["zh-CN"] = "灯"

        self.properties[On.IID] = On()
        self.properties[Brightness.IID] = Brightness()
        self.properties[ColorTemperature.IID] = ColorTemperature()
        self.properties[Name.IID] = Name()

        self.actions[Toggle.IID] = Toggle()


    # 开关
    def on_(self) -> On:
        return self.properties[On.IID] # type: ignore[no-any-return]

    # 亮度
    def brightness_(self) -> Brightness:
        return self.properties[Brightness.IID] # type: ignore[no-any-return]

    # 色温
    def color_temperature_(self) -> ColorTemperature:
        return self.properties[ColorTemperature.IID] # type: ignore[no-any-return]

    # 名称
    def name_(self) -> Name:
        return self.properties[Name.IID] # type: ignore[no-any-return]


    # 开关切換
    def toggle_(self) -> Toggle:
        return self.actions[Toggle.IID] # type: ignore[no-any-return]


