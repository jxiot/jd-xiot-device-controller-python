from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_pm25_density import PropertyPm25Density
from .properties.property_formaldehyde_density import PropertyFormaldehydeDensity
from .properties.property_voc_density import PropertyVocDensity
from .properties.property_temperature import PropertyTemperature
from .properties.property_relative_humidity import PropertyRelativeHumidity
from .properties.property_carbon_dioxide import PropertyCarbonDioxide

# 空气质量传感器
class ServiceAirQualitySensor(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:air-quality-sensor:00000200:shinva:space-y-d60-n1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Air Quality Sensor"
        self.description["zh-CN"] = "空气质量传感器"

        self.properties[PropertyPm25Density.IID] = PropertyPm25Density()
        self.properties[PropertyFormaldehydeDensity.IID] = PropertyFormaldehydeDensity()
        self.properties[PropertyVocDensity.IID] = PropertyVocDensity()
        self.properties[PropertyTemperature.IID] = PropertyTemperature()
        self.properties[PropertyRelativeHumidity.IID] = PropertyRelativeHumidity()
        self.properties[PropertyCarbonDioxide.IID] = PropertyCarbonDioxide()



    # PM2.5
    def property_pm25_density(self) -> PropertyPm25Density:
        return self.properties[PropertyPm25Density.IID] # type: ignore[no-any-return]

    # CH₂O
    def property_formaldehyde_density(self) -> PropertyFormaldehydeDensity:
        return self.properties[PropertyFormaldehydeDensity.IID] # type: ignore[no-any-return]

    # TVOC
    def property_voc_density(self) -> PropertyVocDensity:
        return self.properties[PropertyVocDensity.IID] # type: ignore[no-any-return]

    # 温度
    def property_temperature(self) -> PropertyTemperature:
        return self.properties[PropertyTemperature.IID] # type: ignore[no-any-return]

    # 湿度
    def property_relative_humidity(self) -> PropertyRelativeHumidity:
        return self.properties[PropertyRelativeHumidity.IID] # type: ignore[no-any-return]

    # CO₂
    def property_carbon_dioxide(self) -> PropertyCarbonDioxide:
        return self.properties[PropertyCarbonDioxide.IID] # type: ignore[no-any-return]



