from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_verify_package_v2 import ActionVerifyPackageV2
from .actions.action_install_package_v2 import ActionInstallPackageV2


from .properties.property_path_v2 import PropertyPathV2
from .properties.property_progress_v2 import PropertyProgressV2

# Recovery系统
class ServiceRecoverySystemV2(ServiceController):
    IID: int = 25
    TYPE: str = "urn:jd-spec:service:recovery-system:000000f1:jd:jdzhp01qs:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Recovery System"
        self.description["zh-TW"] = ""
        self.description["zh-CN"] = "Recovery系统"

        self.properties[PropertyPathV2.IID] = PropertyPathV2()
        self.properties[PropertyProgressV2.IID] = PropertyProgressV2()

        self.actions[ActionVerifyPackageV2.IID] = ActionVerifyPackageV2()
        self.actions[ActionInstallPackageV2.IID] = ActionInstallPackageV2()


    # 固件文件路径
    def property_path_v2(self) -> PropertyPathV2:
        return self.properties[PropertyPathV2.IID] # type: ignore[no-any-return]

    # 验证固件包的进度
    def property_progress_v2(self) -> PropertyProgressV2:
        return self.properties[PropertyProgressV2.IID] # type: ignore[no-any-return]


    # 验证固件包
    def action_verify_package_v2(self) -> ActionVerifyPackageV2:
        return self.actions[ActionVerifyPackageV2.IID] # type: ignore[no-any-return]

    # 升级固件包
    def action_install_package_v2(self) -> ActionInstallPackageV2:
        return self.actions[ActionInstallPackageV2.IID] # type: ignore[no-any-return]


