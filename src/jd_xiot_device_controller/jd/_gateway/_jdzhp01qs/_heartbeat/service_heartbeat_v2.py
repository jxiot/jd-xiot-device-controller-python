from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_heartbeat_intertval_v2 import PropertyHeartbeatIntertvalV2
from .properties.property_heartbeat_timeout_v2 import PropertyHeartbeatTimeoutV2

# 蓝牙心跳
class ServiceHeartbeatV2(ServiceController):
    IID: int = 149
    TYPE: str = "urn:jd-spec:service:heartbeat:000007d1:jd:jdzhp01qs:2"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Bluetooth Heartbeat"
        self.description["zh-CN"] = "蓝牙心跳"

        self.properties[PropertyHeartbeatIntertvalV2.IID] = PropertyHeartbeatIntertvalV2()
        self.properties[PropertyHeartbeatTimeoutV2.IID] = PropertyHeartbeatTimeoutV2()



    # 心跳间隔
    def property_heartbeat_intertval_v2(self) -> PropertyHeartbeatIntertvalV2:
        return self.properties[PropertyHeartbeatIntertvalV2.IID] # type: ignore[no-any-return]

    # 心跳超时次数
    def property_heartbeat_timeout_v2(self) -> PropertyHeartbeatTimeoutV2:
        return self.properties[PropertyHeartbeatTimeoutV2.IID] # type: ignore[no-any-return]



