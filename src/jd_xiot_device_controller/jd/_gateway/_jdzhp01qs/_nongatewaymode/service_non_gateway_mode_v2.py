from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_log_out_v2 import ActionLogOutV2
from .actions.action_set_gateway_information_v2 import ActionSetGatewayInformationV2

from .events.event_pin_got_v2 import EventPinGotV2
from .events.event_gateway_information_got_v2 import EventGatewayInformationGotV2
from .events.event_device_unbind_v2 import EventDeviceUnbindV2

from .properties.property_pin_v2 import PropertyPinV2
from .properties.property_did_v2 import PropertyDidV2
from .properties.property_pid_v2 import PropertyPidV2
from .properties.property_name_v2 import PropertyNameV2
from .properties.property_product_version_v2 import PropertyProductVersionV2

# 非网关模式
class ServiceNonGatewayModeV2(ServiceController):
    IID: int = 103
    TYPE: str = "urn:jd-spec:service:non-gateway-mode:00004bdd:jd:jdzhp01qs:2"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "non gateway mode"
        self.description["zh-CN"] = "非网关模式"

        self.properties[PropertyPinV2.IID] = PropertyPinV2()
        self.properties[PropertyDidV2.IID] = PropertyDidV2()
        self.properties[PropertyPidV2.IID] = PropertyPidV2()
        self.properties[PropertyNameV2.IID] = PropertyNameV2()
        self.properties[PropertyProductVersionV2.IID] = PropertyProductVersionV2()

        self.actions[ActionLogOutV2.IID] = ActionLogOutV2()
        self.actions[ActionSetGatewayInformationV2.IID] = ActionSetGatewayInformationV2()

        self.events[EventPinGotV2.IID] = EventPinGotV2()
        self.events[EventGatewayInformationGotV2.IID] = EventGatewayInformationGotV2()
        self.events[EventDeviceUnbindV2.IID] = EventDeviceUnbindV2()

    # pin
    def property_pin_v2(self) -> PropertyPinV2:
        return self.properties[PropertyPinV2.IID] # type: ignore[no-any-return]

    # 设备did
    def property_did_v2(self) -> PropertyDidV2:
        return self.properties[PropertyDidV2.IID] # type: ignore[no-any-return]

    # 产品ID
    def property_pid_v2(self) -> PropertyPidV2:
        return self.properties[PropertyPidV2.IID] # type: ignore[no-any-return]

    # 名称
    def property_name_v2(self) -> PropertyNameV2:
        return self.properties[PropertyNameV2.IID] # type: ignore[no-any-return]

    # 产品版本
    def property_product_version_v2(self) -> PropertyProductVersionV2:
        return self.properties[PropertyProductVersionV2.IID] # type: ignore[no-any-return]


    # 账号登出
    def action_log_out_v2(self) -> ActionLogOutV2:
        return self.actions[ActionLogOutV2.IID] # type: ignore[no-any-return]

    # 设置网关信息
    def action_set_gateway_information_v2(self) -> ActionSetGatewayInformationV2:
        return self.actions[ActionSetGatewayInformationV2.IID] # type: ignore[no-any-return]


    # 账号获取
    def event_pin_got_v2(self) -> EventPinGotV2:
        return self.events[EventPinGotV2.IID] # type: ignore[no-any-return]

    # 网关信息获取
    def event_gateway_information_got_v2(self) -> EventGatewayInformationGotV2:
        return self.events[EventGatewayInformationGotV2.IID] # type: ignore[no-any-return]

    # 子设备解绑
    def event_device_unbind_v2(self) -> EventDeviceUnbindV2:
        return self.events[EventDeviceUnbindV2.IID] # type: ignore[no-any-return]

