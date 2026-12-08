from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_air_quality import PropertyAirQuality
from .properties.property_pm2_5_density import PropertyPm25Density
from .properties.property_allergen_density import PropertyAllergenDensity
from .properties.property_formaldehyde_density import PropertyFormaldehydeDensity
from .properties.property_voc_density import PropertyVocDensity
from .properties.property_temperature import PropertyTemperature
from .properties.property_relative_humidity import PropertyRelativeHumidity
from .properties.property_carbon_dioxide_alarm import PropertyCarbonDioxideAlarm

# 空气质量传感器
class ServiceAirQualitySensor(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:air-quality-sensor:00000200:meitai:kj900f-x99:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Air Quality Sensor"
        self.description["zh-CN"] = "空气质量传感器"

        self.properties[PropertyAirQuality.IID] = PropertyAirQuality()
        self.properties[PropertyPm25Density.IID] = PropertyPm25Density()
        self.properties[PropertyAllergenDensity.IID] = PropertyAllergenDensity()
        self.properties[PropertyFormaldehydeDensity.IID] = PropertyFormaldehydeDensity()
        self.properties[PropertyVocDensity.IID] = PropertyVocDensity()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyRelativeHumidity.IID] = PropertyRelativeHumidity()
        self.properties[PropertyCarbonDioxideAlarm.IID] = PropertyCarbonDioxideAlarm()



    # 空气质量
    def property_air_quality(self) -> PropertyAirQuality:
        return self.properties[PropertyAirQuality.IID] # type: ignore[no-any-return]

    # PM2.5
    def property_pm2_5_density(self) -> PropertyPm25Density:
        return self.properties[PropertyPm25Density.IID] # type: ignore[no-any-return]

    # AAL
    def property_allergen_density(self) -> PropertyAllergenDensity:
        return self.properties[PropertyAllergenDensity.IID] # type: ignore[no-any-return]

    # 甲醛
    def property_formaldehyde_density(self) -> PropertyFormaldehydeDensity:
        return self.properties[PropertyFormaldehydeDensity.IID] # type: ignore[no-any-return]

    # VOC
    def property_voc_density(self) -> PropertyVocDensity:
        return self.properties[PropertyVocDensity.IID] # type: ignore[no-any-return]

    # 温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 湿度
    def property_relative_humidity(self) -> PropertyRelativeHumidity:
        return self.properties[PropertyRelativeHumidity.IID] # type: ignore[no-any-return]

    # 二氧化碳提醒
    def property_carbon_dioxide_alarm(self) -> PropertyCarbonDioxideAlarm:
        return self.properties[PropertyCarbonDioxideAlarm.IID] # type: ignore[no-any-return]



