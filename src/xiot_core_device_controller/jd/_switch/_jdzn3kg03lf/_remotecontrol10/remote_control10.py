from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController


from .events.single_click import SingleClick
from .events.double_click import DoubleClick

from .properties.name import Name

# 中键
class RemoteControl10(ServiceController):
    IID: int = 10
    TYPE: str = "urn:jd-spec:service:remote-control:000007d5:jd:jdzn3kg03lf:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Middle Button"
        self.description["zh-CN"] = "中键"

        self.properties[Name.IID] = Name()


        self.events[SingleClick.IID] = SingleClick()
        self.events[DoubleClick.IID] = DoubleClick()

    # 名称
    def name_(self) -> Name:
        return self.properties[Name.IID] # type: ignore[no-any-return]



    # 单击
    def single_click_(self) -> SingleClick:
        return self.events[SingleClick.IID] # type: ignore[no-any-return]

    # 双击
    def double_click_(self) -> DoubleClick:
        return self.events[DoubleClick.IID] # type: ignore[no-any-return]

