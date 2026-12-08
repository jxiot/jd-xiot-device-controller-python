from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_temperature import PropertyTemperature
from .properties.property_water_remind import PropertyWaterRemind
from .properties.property_health_remind import PropertyHealthRemind
from .properties.property_nodisturb_remind import PropertyNodisturbRemind
from .properties.property_temperature_remind import PropertyTemperatureRemind
from .properties.property_address import PropertyAddress
from .properties.property_weather_forecast import PropertyWeatherForecast
from .properties.property_screencast_messages import PropertyScreencastMessages
from .properties.property_water_cup_position import PropertyWaterCupPosition
from .properties.property_pre_wifi import PropertyPreWifi

# 水杯
class ServiceSmartCup(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:smart-cup:00000001:haers:hdm_450_16_debug:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Cup"
        self.description["zh-CN"] = "水杯"

        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyWaterRemind.IID] = PropertyWaterRemind()
        self.properties[PropertyHealthRemind.IID] = PropertyHealthRemind()
        self.properties[PropertyNodisturbRemind.IID] = PropertyNodisturbRemind()
        self.properties[PropertyTemperatureRemind.IID] = PropertyTemperatureRemind()
        self.properties[PropertyAddress.IID] = PropertyAddress()
        self.properties[PropertyWeatherForecast.IID] = PropertyWeatherForecast()
        self.properties[PropertyScreencastMessages.IID] = PropertyScreencastMessages()
        self.properties[PropertyWaterCupPosition.IID] = PropertyWaterCupPosition()
        self.properties[PropertyPreWifi.IID] = PropertyPreWifi()



    # 当前温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 饮水提醒
    def property_water_remind(self) -> PropertyWaterRemind:
        return self.properties[PropertyWaterRemind.IID] # type: ignore[no-any-return]

    # 健康提醒
    def property_health_remind(self) -> PropertyHealthRemind:
        return self.properties[PropertyHealthRemind.IID] # type: ignore[no-any-return]

    # 免打扰提醒
    def property_nodisturb_remind(self) -> PropertyNodisturbRemind:
        return self.properties[PropertyNodisturbRemind.IID] # type: ignore[no-any-return]

    # 温度提醒
    def property_temperature_remind(self) -> PropertyTemperatureRemind:
        return self.properties[PropertyTemperatureRemind.IID] # type: ignore[no-any-return]

    # 地址
    def property_address(self) -> PropertyAddress:
        return self.properties[PropertyAddress.IID] # type: ignore[no-any-return]

    # 天气预报
    def property_weather_forecast(self) -> PropertyWeatherForecast:
        return self.properties[PropertyWeatherForecast.IID] # type: ignore[no-any-return]

    # 投屏消息
    def property_screencast_messages(self) -> PropertyScreencastMessages:
        return self.properties[PropertyScreencastMessages.IID] # type: ignore[no-any-return]

    # 水杯位置
    def property_water_cup_position(self) -> PropertyWaterCupPosition:
        return self.properties[PropertyWaterCupPosition.IID] # type: ignore[no-any-return]

    # 预存Wi-Fi信息
    def property_pre_wifi(self) -> PropertyPreWifi:
        return self.properties[PropertyPreWifi.IID] # type: ignore[no-any-return]



