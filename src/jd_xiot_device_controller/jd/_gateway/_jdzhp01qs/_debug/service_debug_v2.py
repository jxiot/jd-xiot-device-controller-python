from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_debug_enable_v2 import PropertyDebugEnableV2
from .properties.property_url_v2 import PropertyUrlV2
from .properties.property_port_v2 import PropertyPortV2
from .properties.property_token_v2 import PropertyTokenV2

# 调试
class ServiceDebugV2(ServiceController):
    IID: int = 3
    TYPE: str = "urn:jd-spec:service:debug:00000c81:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Debug"
        self.description["zh-CN"] = "调试"

        self.properties[PropertyDebugEnableV2.IID] = PropertyDebugEnableV2()
        self.properties[PropertyUrlV2.IID] = PropertyUrlV2()
        self.properties[PropertyPortV2.IID] = PropertyPortV2()
        self.properties[PropertyTokenV2.IID] = PropertyTokenV2()



    # 调试功能开关
    def property_debug_enable_v2(self) -> PropertyDebugEnableV2:
        return self.properties[PropertyDebugEnableV2.IID] # type: ignore[no-any-return]

    # RTTY URL
    def property_url_v2(self) -> PropertyUrlV2:
        return self.properties[PropertyUrlV2.IID] # type: ignore[no-any-return]

    # RTTY PORT
    def property_port_v2(self) -> PropertyPortV2:
        return self.properties[PropertyPortV2.IID] # type: ignore[no-any-return]

    # RTTY TOKEN
    def property_token_v2(self) -> PropertyTokenV2:
        return self.properties[PropertyTokenV2.IID] # type: ignore[no-any-return]



