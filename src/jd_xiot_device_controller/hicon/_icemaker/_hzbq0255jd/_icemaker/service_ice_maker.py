from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_ice_mode import PropertyIceMode
from .properties.property_cleaning import PropertyCleaning
from .properties.property_power_on_timer import PropertyPowerOnTimer
from .properties.property_power_off_timer import PropertyPowerOffTimer
from .properties.property_system_status import PropertySystemStatus
from .properties.property_ice_thickness import PropertyIceThickness
from .properties.property_ice_count import PropertyIceCount
from .properties.property_ice_remaining_time import PropertyIceRemainingTime
from .properties.property_cleaning_remaining_time import PropertyCleaningRemainingTime
from .properties.property_tds_value import PropertyTdsValue
from .properties.property_ice_full_status import PropertyIceFullStatus
from .properties.property_water_shortage_status import PropertyWaterShortageStatus

# 制冰机
class ServiceIceMaker(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:ice-maker:00000001:hicon:hzbq-0255-jd:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Ice Maker"
        self.description["zh-CN"] = "制冰机"

        self.properties[PropertyIceMode.IID] = PropertyIceMode()
        self.properties[PropertyCleaning.IID] = PropertyCleaning()
        self.properties[PropertyPowerOnTimer.IID] = PropertyPowerOnTimer()
        self.properties[PropertyPowerOffTimer.IID] = PropertyPowerOffTimer()
        self.properties[PropertySystemStatus.IID] = PropertySystemStatus()
        self.properties[PropertyIceThickness.IID] = PropertyIceThickness()
        self.properties[PropertyIceCount.IID] = PropertyIceCount()
        self.properties[PropertyIceRemainingTime.IID] = PropertyIceRemainingTime()
        self.properties[PropertyCleaningRemainingTime.IID] = PropertyCleaningRemainingTime()
        self.properties[PropertyTdsValue.IID] = PropertyTdsValue()
        self.properties[PropertyIceFullStatus.IID] = PropertyIceFullStatus()
        self.properties[PropertyWaterShortageStatus.IID] = PropertyWaterShortageStatus()



    # 制冰模式
    def property_ice_mode(self) -> PropertyIceMode:
        return self.properties[PropertyIceMode.IID] # type: ignore[no-any-return]

    # 清洗开关
    def property_cleaning(self) -> PropertyCleaning:
        return self.properties[PropertyCleaning.IID] # type: ignore[no-any-return]

    # 开机倒计时
    def property_power_on_timer(self) -> PropertyPowerOnTimer:
        return self.properties[PropertyPowerOnTimer.IID] # type: ignore[no-any-return]

    # 关机倒计时
    def property_power_off_timer(self) -> PropertyPowerOffTimer:
        return self.properties[PropertyPowerOffTimer.IID] # type: ignore[no-any-return]

    # 系统工作状态
    def property_system_status(self) -> PropertySystemStatus:
        return self.properties[PropertySystemStatus.IID] # type: ignore[no-any-return]

    # 冰厚档位
    def property_ice_thickness(self) -> PropertyIceThickness:
        return self.properties[PropertyIceThickness.IID] # type: ignore[no-any-return]

    # 制冰个数
    def property_ice_count(self) -> PropertyIceCount:
        return self.properties[PropertyIceCount.IID] # type: ignore[no-any-return]

    # 制冰剩余时间
    def property_ice_remaining_time(self) -> PropertyIceRemainingTime:
        return self.properties[PropertyIceRemainingTime.IID] # type: ignore[no-any-return]

    # 清洗剩余时间
    def property_cleaning_remaining_time(self) -> PropertyCleaningRemainingTime:
        return self.properties[PropertyCleaningRemainingTime.IID] # type: ignore[no-any-return]

    # TDS值
    def property_tds_value(self) -> PropertyTdsValue:
        return self.properties[PropertyTdsValue.IID] # type: ignore[no-any-return]

    # 冰满状态
    def property_ice_full_status(self) -> PropertyIceFullStatus:
        return self.properties[PropertyIceFullStatus.IID] # type: ignore[no-any-return]

    # 缺水状态
    def property_water_shortage_status(self) -> PropertyWaterShortageStatus:
        return self.properties[PropertyWaterShortageStatus.IID] # type: ignore[no-any-return]



