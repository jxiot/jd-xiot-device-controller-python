from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_on import PropertyOn

# 茶吧机
class ServiceTeaBar(ServiceController):
    IID: int = 1006
    TYPE: str = "urn:jd-spec:service:tea-bar:0000711d:chiarune:my-dan7009b:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Tea Bar"
        self.description["zh-CN"] = "茶吧机"

        self.properties[PropertyOn.IID] = PropertyOn()



    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]



