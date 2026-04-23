from xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.on import On

# 中继
class Repeater(ServiceController):
    IID: int = 130
    TYPE: str = "urn:jd-spec:service:repeater:000009ca:jd:jdzn2kg02lf:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Repeater"
        self.description["zh-CN"] = "中继"

        self.properties[On.IID] = On()



    # 开关
    def on_(self) -> On:
        return self.properties[On.IID] # type: ignore[no-any-return]



