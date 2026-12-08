from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_start_easylink_v2 import ActionStartEasylinkV2
from .actions.action_delete_easylink_v2 import ActionDeleteEasylinkV2


from .properties.property_firmware_revision_v2 import PropertyFirmwareRevisionV2
from .properties.property_manufacturer_v2 import PropertyManufacturerV2
from .properties.property_hardware_revision_v2 import PropertyHardwareRevisionV2
from .properties.property_ipv4_subnet_mask_v2 import PropertyIpv4SubnetMaskV2
from .properties.property_serial_number_v2 import PropertySerialNumberV2
from .properties.property_mac_address_v2 import PropertyMacAddressV2
from .properties.property_ip_v2 import PropertyIpV2
from .properties.property_support_time_configuration_for_automation_v2 import PropertySupportTimeConfigurationForAutomationV2
from .properties.property_support_scene_embed_for_automation_v2 import PropertySupportSceneEmbedForAutomationV2
from .properties.property_rssi_v2 import PropertyRssiV2
from .properties.property_gateway_v2 import PropertyGatewayV2

# 设备信息
class ServiceDeviceInformationV2(ServiceController):
    IID: int = 1
    TYPE: str = "urn:jd-spec:service:device-information:00000001:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Device Information"
        self.description["zh-CN"] = "设备信息"

        self.properties[PropertyFirmwareRevisionV2.IID] = PropertyFirmwareRevisionV2()
        self.properties[PropertyManufacturerV2.IID] = PropertyManufacturerV2()
        self.properties[PropertyHardwareRevisionV2.IID] = PropertyHardwareRevisionV2()
        self.properties[PropertyIpv4SubnetMaskV2.IID] = PropertyIpv4SubnetMaskV2()
        self.properties[PropertySerialNumberV2.IID] = PropertySerialNumberV2()
        self.properties[PropertyMacAddressV2.IID] = PropertyMacAddressV2()
        self.properties[PropertyIpV2.IID] = PropertyIpV2()
        self.properties[PropertySupportTimeConfigurationForAutomationV2.IID] = PropertySupportTimeConfigurationForAutomationV2()
        self.properties[PropertySupportSceneEmbedForAutomationV2.IID] = PropertySupportSceneEmbedForAutomationV2()
        self.properties[PropertyRssiV2.IID] = PropertyRssiV2()
        self.properties[PropertyGatewayV2.IID] = PropertyGatewayV2()

        self.actions[ActionStartEasylinkV2.IID] = ActionStartEasylinkV2()
        self.actions[ActionDeleteEasylinkV2.IID] = ActionDeleteEasylinkV2()


    # 固件版本
    def property_firmware_revision_v2(self) -> PropertyFirmwareRevisionV2:
        return self.properties[PropertyFirmwareRevisionV2.IID] # type: ignore[no-any-return]

    # 厂商
    def property_manufacturer_v2(self) -> PropertyManufacturerV2:
        return self.properties[PropertyManufacturerV2.IID] # type: ignore[no-any-return]

    # 硬件版本
    def property_hardware_revision_v2(self) -> PropertyHardwareRevisionV2:
        return self.properties[PropertyHardwareRevisionV2.IID] # type: ignore[no-any-return]

    # 子网掩码
    def property_ipv4_subnet_mask_v2(self) -> PropertyIpv4SubnetMaskV2:
        return self.properties[PropertyIpv4SubnetMaskV2.IID] # type: ignore[no-any-return]

    # 序列号
    def property_serial_number_v2(self) -> PropertySerialNumberV2:
        return self.properties[PropertySerialNumberV2.IID] # type: ignore[no-any-return]

    # 设备本机 Mac 地址
    def property_mac_address_v2(self) -> PropertyMacAddressV2:
        return self.properties[PropertyMacAddressV2.IID] # type: ignore[no-any-return]

    # ipv4地址
    def property_ip_v2(self) -> PropertyIpV2:
        return self.properties[PropertyIpV2.IID] # type: ignore[no-any-return]

    # 网关本地自动化是否支持时间配置
    def property_support_time_configuration_for_automation_v2(self) -> PropertySupportTimeConfigurationForAutomationV2:
        return self.properties[PropertySupportTimeConfigurationForAutomationV2.IID] # type: ignore[no-any-return]

    # 网关本地自动化是否支持嵌入场景
    def property_support_scene_embed_for_automation_v2(self) -> PropertySupportSceneEmbedForAutomationV2:
        return self.properties[PropertySupportSceneEmbedForAutomationV2.IID] # type: ignore[no-any-return]

    # Wi-Fi信号强度
    def property_rssi_v2(self) -> PropertyRssiV2:
        return self.properties[PropertyRssiV2.IID] # type: ignore[no-any-return]

    # 网关功能
    def property_gateway_v2(self) -> PropertyGatewayV2:
        return self.properties[PropertyGatewayV2.IID] # type: ignore[no-any-return]


    # 打开爽连
    def action_start_easylink_v2(self) -> ActionStartEasylinkV2:
        return self.actions[ActionStartEasylinkV2.IID] # type: ignore[no-any-return]

    # 删除爽连
    def action_delete_easylink_v2(self) -> ActionDeleteEasylinkV2:
        return self.actions[ActionDeleteEasylinkV2.IID] # type: ignore[no-any-return]


