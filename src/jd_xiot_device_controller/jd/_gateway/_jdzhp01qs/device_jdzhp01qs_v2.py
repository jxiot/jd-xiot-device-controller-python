from ....device_mapping import register_device

from jd_xiot_core.spec.typedef.definition.urn.device_type import DeviceType
from jd_xiot_core.support.typedef.controller.device_controller import DeviceController

from ._button128.service_button128_v2 import ServiceButton128V2
from ._deviceinformation.service_device_information_v2 import ServiceDeviceInformationV2
from ._button129.service_button129_v2 import ServiceButton129V2
from ._button130.service_button130_v2 import ServiceButton130V2
from ._debug.service_debug_v2 import ServiceDebugV2
from ._button131.service_button131_v2 import ServiceButton131V2
from ._groupmanagement.service_group_management_v2 import ServiceGroupManagementV2
from ._button132.service_button132_v2 import ServiceButton132V2
from ._otamanagement.service_ota_management_v2 import ServiceOtaManagementV2
from ._button133.service_button133_v2 import ServiceButton133V2
from ._bledevicemanagement.service_ble_device_management_v2 import ServiceBleDeviceManagementV2
from ._button134.service_button134_v2 import ServiceButton134V2
from ._zigbeedevicemanagement.service_zigbee_device_management_v2 import ServiceZigbeeDeviceManagementV2
from ._button135.service_button135_v2 import ServiceButton135V2
from ._rulemanagement.service_rule_management_v2 import ServiceRuleManagementV2
from ._button136.service_button136_v2 import ServiceButton136V2
from ._button137.service_button137_v2 import ServiceButton137V2
from ._button138.service_button138_v2 import ServiceButton138V2
from ._button139.service_button139_v2 import ServiceButton139V2
from ._lightpanel140.service_light_panel140_v2 import ServiceLightPanel140V2
from ._lightpanel141.service_light_panel141_v2 import ServiceLightPanel141V2
from ._curtainpanel142.service_curtain_panel142_v2 import ServiceCurtainPanel142V2
from ._curtainpanel143.service_curtain_panel143_v2 import ServiceCurtainPanel143V2
from ._voice.service_voice_v2 import ServiceVoiceV2
from ._systemsetup.service_system_setup_v2 import ServiceSystemSetupV2
from ._repeater.service_repeater_v2 import ServiceRepeaterV2
from ._switch18.service_switch18_v2 import ServiceSwitch18V2
from ._multiswitchcontrol.service_multi_switch_control_v2 import ServiceMultiSwitchControlV2
from ._switch19.service_switch19_v2 import ServiceSwitch19V2
from ._alarm.service_alarm_v2 import ServiceAlarmV2
from ._switch20.service_switch20_v2 import ServiceSwitch20V2
from ._desktopmanagement.service_desktop_management_v2 import ServiceDesktopManagementV2
from ._heartbeat.service_heartbeat_v2 import ServiceHeartbeatV2
from ._recoverysystem.service_recovery_system_v2 import ServiceRecoverySystemV2
from ._test.service_test_v2 import ServiceTestV2
from ._nongatewaymode.service_non_gateway_mode_v2 import ServiceNonGatewayModeV2

# 智慧屏4英寸
@register_device
class DeviceJdzhp01qsV2(DeviceController):
    TYPE: str = "urn:jd-spec:device:gateway:0000012d:jd:jdzhp01qs:2"

    def __init__(self):
        super().__init__(DeviceType(string = self.TYPE))

        self.description["en-US"] = "Smart Screen 4 inch"
        self.description["zh-CN"] = "智慧屏4英寸"

        self.services[ServiceButton128V2.IID] = ServiceButton128V2()
        self.services[ServiceDeviceInformationV2.IID] = ServiceDeviceInformationV2()
        self.services[ServiceButton129V2.IID] = ServiceButton129V2()
        self.services[ServiceButton130V2.IID] = ServiceButton130V2()
        self.services[ServiceDebugV2.IID] = ServiceDebugV2()
        self.services[ServiceButton131V2.IID] = ServiceButton131V2()
        self.services[ServiceGroupManagementV2.IID] = ServiceGroupManagementV2()
        self.services[ServiceButton132V2.IID] = ServiceButton132V2()
        self.services[ServiceOtaManagementV2.IID] = ServiceOtaManagementV2()
        self.services[ServiceButton133V2.IID] = ServiceButton133V2()
        self.services[ServiceBleDeviceManagementV2.IID] = ServiceBleDeviceManagementV2()
        self.services[ServiceButton134V2.IID] = ServiceButton134V2()
        self.services[ServiceZigbeeDeviceManagementV2.IID] = ServiceZigbeeDeviceManagementV2()
        self.services[ServiceButton135V2.IID] = ServiceButton135V2()
        self.services[ServiceRuleManagementV2.IID] = ServiceRuleManagementV2()
        self.services[ServiceButton136V2.IID] = ServiceButton136V2()
        self.services[ServiceButton137V2.IID] = ServiceButton137V2()
        self.services[ServiceButton138V2.IID] = ServiceButton138V2()
        self.services[ServiceButton139V2.IID] = ServiceButton139V2()
        self.services[ServiceLightPanel140V2.IID] = ServiceLightPanel140V2()
        self.services[ServiceLightPanel141V2.IID] = ServiceLightPanel141V2()
        self.services[ServiceCurtainPanel142V2.IID] = ServiceCurtainPanel142V2()
        self.services[ServiceCurtainPanel143V2.IID] = ServiceCurtainPanel143V2()
        self.services[ServiceVoiceV2.IID] = ServiceVoiceV2()
        self.services[ServiceSystemSetupV2.IID] = ServiceSystemSetupV2()
        self.services[ServiceRepeaterV2.IID] = ServiceRepeaterV2()
        self.services[ServiceSwitch18V2.IID] = ServiceSwitch18V2()
        self.services[ServiceMultiSwitchControlV2.IID] = ServiceMultiSwitchControlV2()
        self.services[ServiceSwitch19V2.IID] = ServiceSwitch19V2()
        self.services[ServiceAlarmV2.IID] = ServiceAlarmV2()
        self.services[ServiceSwitch20V2.IID] = ServiceSwitch20V2()
        self.services[ServiceDesktopManagementV2.IID] = ServiceDesktopManagementV2()
        self.services[ServiceHeartbeatV2.IID] = ServiceHeartbeatV2()
        self.services[ServiceRecoverySystemV2.IID] = ServiceRecoverySystemV2()
        self.services[ServiceTestV2.IID] = ServiceTestV2()
        self.services[ServiceNonGatewayModeV2.IID] = ServiceNonGatewayModeV2()

    # 按键 1
    def service_button128_v2(self) -> ServiceButton128V2:
        return self.services[ServiceButton128V2.IID] # type: ignore[no-any-return]

    # 设备信息
    def service_device_information_v2(self) -> ServiceDeviceInformationV2:
        return self.services[ServiceDeviceInformationV2.IID] # type: ignore[no-any-return]

    # 按键 2
    def service_button129_v2(self) -> ServiceButton129V2:
        return self.services[ServiceButton129V2.IID] # type: ignore[no-any-return]

    # 按键 3
    def service_button130_v2(self) -> ServiceButton130V2:
        return self.services[ServiceButton130V2.IID] # type: ignore[no-any-return]

    # 调试
    def service_debug_v2(self) -> ServiceDebugV2:
        return self.services[ServiceDebugV2.IID] # type: ignore[no-any-return]

    # 按键 4
    def service_button131_v2(self) -> ServiceButton131V2:
        return self.services[ServiceButton131V2.IID] # type: ignore[no-any-return]

    # 组管理
    def service_group_management_v2(self) -> ServiceGroupManagementV2:
        return self.services[ServiceGroupManagementV2.IID] # type: ignore[no-any-return]

    # 按键 5
    def service_button132_v2(self) -> ServiceButton132V2:
        return self.services[ServiceButton132V2.IID] # type: ignore[no-any-return]

    # ota管理服务
    def service_ota_management_v2(self) -> ServiceOtaManagementV2:
        return self.services[ServiceOtaManagementV2.IID] # type: ignore[no-any-return]

    # 按键 6
    def service_button133_v2(self) -> ServiceButton133V2:
        return self.services[ServiceButton133V2.IID] # type: ignore[no-any-return]

    # 蓝牙设备管理服务
    def service_ble_device_management_v2(self) -> ServiceBleDeviceManagementV2:
        return self.services[ServiceBleDeviceManagementV2.IID] # type: ignore[no-any-return]

    # 按键 7
    def service_button134_v2(self) -> ServiceButton134V2:
        return self.services[ServiceButton134V2.IID] # type: ignore[no-any-return]

    # zigbee设备管理服务
    def service_zigbee_device_management_v2(self) -> ServiceZigbeeDeviceManagementV2:
        return self.services[ServiceZigbeeDeviceManagementV2.IID] # type: ignore[no-any-return]

    # 按键 8
    def service_button135_v2(self) -> ServiceButton135V2:
        return self.services[ServiceButton135V2.IID] # type: ignore[no-any-return]

    # 场景管理服务
    def service_rule_management_v2(self) -> ServiceRuleManagementV2:
        return self.services[ServiceRuleManagementV2.IID] # type: ignore[no-any-return]

    # 按键 9
    def service_button136_v2(self) -> ServiceButton136V2:
        return self.services[ServiceButton136V2.IID] # type: ignore[no-any-return]

    # 按键 10
    def service_button137_v2(self) -> ServiceButton137V2:
        return self.services[ServiceButton137V2.IID] # type: ignore[no-any-return]

    # 按键 11
    def service_button138_v2(self) -> ServiceButton138V2:
        return self.services[ServiceButton138V2.IID] # type: ignore[no-any-return]

    # 按键 12
    def service_button139_v2(self) -> ServiceButton139V2:
        return self.services[ServiceButton139V2.IID] # type: ignore[no-any-return]

    # 灯控面板
    def service_light_panel140_v2(self) -> ServiceLightPanel140V2:
        return self.services[ServiceLightPanel140V2.IID] # type: ignore[no-any-return]

    # 灯控面板
    def service_light_panel141_v2(self) -> ServiceLightPanel141V2:
        return self.services[ServiceLightPanel141V2.IID] # type: ignore[no-any-return]

    # 窗帘面板
    def service_curtain_panel142_v2(self) -> ServiceCurtainPanel142V2:
        return self.services[ServiceCurtainPanel142V2.IID] # type: ignore[no-any-return]

    # 窗帘面板
    def service_curtain_panel143_v2(self) -> ServiceCurtainPanel143V2:
        return self.services[ServiceCurtainPanel143V2.IID] # type: ignore[no-any-return]

    # 语音服务
    def service_voice_v2(self) -> ServiceVoiceV2:
        return self.services[ServiceVoiceV2.IID] # type: ignore[no-any-return]

    # 系统设置
    def service_system_setup_v2(self) -> ServiceSystemSetupV2:
        return self.services[ServiceSystemSetupV2.IID] # type: ignore[no-any-return]

    # 中继
    def service_repeater_v2(self) -> ServiceRepeaterV2:
        return self.services[ServiceRepeaterV2.IID] # type: ignore[no-any-return]

    # 开关 1
    def service_switch18_v2(self) -> ServiceSwitch18V2:
        return self.services[ServiceSwitch18V2.IID] # type: ignore[no-any-return]

    # 多路开关控制
    def service_multi_switch_control_v2(self) -> ServiceMultiSwitchControlV2:
        return self.services[ServiceMultiSwitchControlV2.IID] # type: ignore[no-any-return]

    # 开关 2
    def service_switch19_v2(self) -> ServiceSwitch19V2:
        return self.services[ServiceSwitch19V2.IID] # type: ignore[no-any-return]

    # 闹钟
    def service_alarm_v2(self) -> ServiceAlarmV2:
        return self.services[ServiceAlarmV2.IID] # type: ignore[no-any-return]

    # 开关 3
    def service_switch20_v2(self) -> ServiceSwitch20V2:
        return self.services[ServiceSwitch20V2.IID] # type: ignore[no-any-return]

    # 桌面管理
    def service_desktop_management_v2(self) -> ServiceDesktopManagementV2:
        return self.services[ServiceDesktopManagementV2.IID] # type: ignore[no-any-return]

    # 蓝牙心跳
    def service_heartbeat_v2(self) -> ServiceHeartbeatV2:
        return self.services[ServiceHeartbeatV2.IID] # type: ignore[no-any-return]

    # Recovery系统
    def service_recovery_system_v2(self) -> ServiceRecoverySystemV2:
        return self.services[ServiceRecoverySystemV2.IID] # type: ignore[no-any-return]

    # 测试服务
    def service_test_v2(self) -> ServiceTestV2:
        return self.services[ServiceTestV2.IID] # type: ignore[no-any-return]

    # 非网关模式
    def service_non_gateway_mode_v2(self) -> ServiceNonGatewayModeV2:
        return self.services[ServiceNonGatewayModeV2.IID] # type: ignore[no-any-return]

