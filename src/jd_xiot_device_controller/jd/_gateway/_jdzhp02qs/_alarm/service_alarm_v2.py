from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_time_v2 import PropertyTimeV2
from .properties.property_on_v2 import PropertyOnV2
from .properties.property_enabled_v2 import PropertyEnabledV2
from .properties.property_mode4_v2 import PropertyMode4V2
from .properties.property_mode5_v2 import PropertyMode5V2
from .properties.property_used_v2 import PropertyUsedV2
from .properties.property_alarm_instance10_v2 import PropertyAlarmInstance10V2
from .properties.property_alarm_instance11_v2 import PropertyAlarmInstance11V2
from .properties.property_alarm_instance12_v2 import PropertyAlarmInstance12V2
from .properties.property_alarm_instance13_v2 import PropertyAlarmInstance13V2
from .properties.property_alarm_instance14_v2 import PropertyAlarmInstance14V2
from .properties.property_alarm_instance15_v2 import PropertyAlarmInstance15V2
from .properties.property_alarm_instance16_v2 import PropertyAlarmInstance16V2
from .properties.property_alarm_instance17_v2 import PropertyAlarmInstance17V2
from .properties.property_alarm_instance18_v2 import PropertyAlarmInstance18V2
from .properties.property_alarm_instance19_v2 import PropertyAlarmInstance19V2
from .properties.property_alarm_instance20_v2 import PropertyAlarmInstance20V2
from .properties.property_alarm_instance21_v2 import PropertyAlarmInstance21V2
from .properties.property_alarm_instance22_v2 import PropertyAlarmInstance22V2
from .properties.property_alarm_instance23_v2 import PropertyAlarmInstance23V2
from .properties.property_alarm_instance24_v2 import PropertyAlarmInstance24V2
from .properties.property_alarm_instance25_v2 import PropertyAlarmInstance25V2
from .properties.property_alarm_instance26_v2 import PropertyAlarmInstance26V2
from .properties.property_alarm_instance27_v2 import PropertyAlarmInstance27V2
from .properties.property_alarm_instance28_v2 import PropertyAlarmInstance28V2
from .properties.property_alarm_instance29_v2 import PropertyAlarmInstance29V2
from .properties.property_alarm_instance30_v2 import PropertyAlarmInstance30V2
from .properties.property_alarm_instance31_v2 import PropertyAlarmInstance31V2
from .properties.property_alarm_instance32_v2 import PropertyAlarmInstance32V2
from .properties.property_alarm_instance33_v2 import PropertyAlarmInstance33V2

# 闹钟
class ServiceAlarmV2(ServiceController):
    IID: int = 147
    TYPE: str = "urn:jd-spec:service:alarm:000007d6:jd:jdzhp02qs:2"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Alarm"
        self.description["zh-CN"] = "闹钟"

        self.properties[PropertyTimeV2.IID] = PropertyTimeV2()
        self.properties[PropertyOnV2.IID] = PropertyOnV2()
        self.properties[PropertyEnabledV2.IID] = PropertyEnabledV2()
        self.properties[PropertyMode4V2.IID] = PropertyMode4V2()
        self.properties[PropertyMode5V2.IID] = PropertyMode5V2()
        self.properties[PropertyUsedV2.IID] = PropertyUsedV2()
        self.properties[PropertyAlarmInstance10V2.IID] = PropertyAlarmInstance10V2()
        self.properties[PropertyAlarmInstance11V2.IID] = PropertyAlarmInstance11V2()
        self.properties[PropertyAlarmInstance12V2.IID] = PropertyAlarmInstance12V2()
        self.properties[PropertyAlarmInstance13V2.IID] = PropertyAlarmInstance13V2()
        self.properties[PropertyAlarmInstance14V2.IID] = PropertyAlarmInstance14V2()
        self.properties[PropertyAlarmInstance15V2.IID] = PropertyAlarmInstance15V2()
        self.properties[PropertyAlarmInstance16V2.IID] = PropertyAlarmInstance16V2()
        self.properties[PropertyAlarmInstance17V2.IID] = PropertyAlarmInstance17V2()
        self.properties[PropertyAlarmInstance18V2.IID] = PropertyAlarmInstance18V2()
        self.properties[PropertyAlarmInstance19V2.IID] = PropertyAlarmInstance19V2()
        self.properties[PropertyAlarmInstance20V2.IID] = PropertyAlarmInstance20V2()
        self.properties[PropertyAlarmInstance21V2.IID] = PropertyAlarmInstance21V2()
        self.properties[PropertyAlarmInstance22V2.IID] = PropertyAlarmInstance22V2()
        self.properties[PropertyAlarmInstance23V2.IID] = PropertyAlarmInstance23V2()
        self.properties[PropertyAlarmInstance24V2.IID] = PropertyAlarmInstance24V2()
        self.properties[PropertyAlarmInstance25V2.IID] = PropertyAlarmInstance25V2()
        self.properties[PropertyAlarmInstance26V2.IID] = PropertyAlarmInstance26V2()
        self.properties[PropertyAlarmInstance27V2.IID] = PropertyAlarmInstance27V2()
        self.properties[PropertyAlarmInstance28V2.IID] = PropertyAlarmInstance28V2()
        self.properties[PropertyAlarmInstance29V2.IID] = PropertyAlarmInstance29V2()
        self.properties[PropertyAlarmInstance30V2.IID] = PropertyAlarmInstance30V2()
        self.properties[PropertyAlarmInstance31V2.IID] = PropertyAlarmInstance31V2()
        self.properties[PropertyAlarmInstance32V2.IID] = PropertyAlarmInstance32V2()
        self.properties[PropertyAlarmInstance33V2.IID] = PropertyAlarmInstance33V2()



    # Cron
    def property_time_v2(self) -> PropertyTimeV2:
        return self.properties[PropertyTimeV2.IID] # type: ignore[no-any-return]

    # 提醒文本
    def property_on_v2(self) -> PropertyOnV2:
        return self.properties[PropertyOnV2.IID] # type: ignore[no-any-return]

    # 启用/停用
    def property_enabled_v2(self) -> PropertyEnabledV2:
        return self.properties[PropertyEnabledV2.IID] # type: ignore[no-any-return]

    # 播报模式
    def property_mode4_v2(self) -> PropertyMode4V2:
        return self.properties[PropertyMode4V2.IID] # type: ignore[no-any-return]

    # 闹钟模式
    def property_mode5_v2(self) -> PropertyMode5V2:
        return self.properties[PropertyMode5V2.IID] # type: ignore[no-any-return]

    # 已使用
    def property_used_v2(self) -> PropertyUsedV2:
        return self.properties[PropertyUsedV2.IID] # type: ignore[no-any-return]

    # 闹钟1
    def property_alarm_instance10_v2(self) -> PropertyAlarmInstance10V2:
        return self.properties[PropertyAlarmInstance10V2.IID] # type: ignore[no-any-return]

    # 闹钟2
    def property_alarm_instance11_v2(self) -> PropertyAlarmInstance11V2:
        return self.properties[PropertyAlarmInstance11V2.IID] # type: ignore[no-any-return]

    # 闹钟3
    def property_alarm_instance12_v2(self) -> PropertyAlarmInstance12V2:
        return self.properties[PropertyAlarmInstance12V2.IID] # type: ignore[no-any-return]

    # 闹钟4
    def property_alarm_instance13_v2(self) -> PropertyAlarmInstance13V2:
        return self.properties[PropertyAlarmInstance13V2.IID] # type: ignore[no-any-return]

    # 闹钟5
    def property_alarm_instance14_v2(self) -> PropertyAlarmInstance14V2:
        return self.properties[PropertyAlarmInstance14V2.IID] # type: ignore[no-any-return]

    # 闹钟6
    def property_alarm_instance15_v2(self) -> PropertyAlarmInstance15V2:
        return self.properties[PropertyAlarmInstance15V2.IID] # type: ignore[no-any-return]

    # 闹钟7
    def property_alarm_instance16_v2(self) -> PropertyAlarmInstance16V2:
        return self.properties[PropertyAlarmInstance16V2.IID] # type: ignore[no-any-return]

    # 闹钟8
    def property_alarm_instance17_v2(self) -> PropertyAlarmInstance17V2:
        return self.properties[PropertyAlarmInstance17V2.IID] # type: ignore[no-any-return]

    # 闹钟9
    def property_alarm_instance18_v2(self) -> PropertyAlarmInstance18V2:
        return self.properties[PropertyAlarmInstance18V2.IID] # type: ignore[no-any-return]

    # 闹钟10
    def property_alarm_instance19_v2(self) -> PropertyAlarmInstance19V2:
        return self.properties[PropertyAlarmInstance19V2.IID] # type: ignore[no-any-return]

    # 闹钟11
    def property_alarm_instance20_v2(self) -> PropertyAlarmInstance20V2:
        return self.properties[PropertyAlarmInstance20V2.IID] # type: ignore[no-any-return]

    # 闹钟12
    def property_alarm_instance21_v2(self) -> PropertyAlarmInstance21V2:
        return self.properties[PropertyAlarmInstance21V2.IID] # type: ignore[no-any-return]

    # 闹钟13
    def property_alarm_instance22_v2(self) -> PropertyAlarmInstance22V2:
        return self.properties[PropertyAlarmInstance22V2.IID] # type: ignore[no-any-return]

    # 闹钟14
    def property_alarm_instance23_v2(self) -> PropertyAlarmInstance23V2:
        return self.properties[PropertyAlarmInstance23V2.IID] # type: ignore[no-any-return]

    # 闹钟15
    def property_alarm_instance24_v2(self) -> PropertyAlarmInstance24V2:
        return self.properties[PropertyAlarmInstance24V2.IID] # type: ignore[no-any-return]

    # 闹钟16
    def property_alarm_instance25_v2(self) -> PropertyAlarmInstance25V2:
        return self.properties[PropertyAlarmInstance25V2.IID] # type: ignore[no-any-return]

    # 闹钟17
    def property_alarm_instance26_v2(self) -> PropertyAlarmInstance26V2:
        return self.properties[PropertyAlarmInstance26V2.IID] # type: ignore[no-any-return]

    # 闹钟18
    def property_alarm_instance27_v2(self) -> PropertyAlarmInstance27V2:
        return self.properties[PropertyAlarmInstance27V2.IID] # type: ignore[no-any-return]

    # 闹钟19
    def property_alarm_instance28_v2(self) -> PropertyAlarmInstance28V2:
        return self.properties[PropertyAlarmInstance28V2.IID] # type: ignore[no-any-return]

    # 闹钟20
    def property_alarm_instance29_v2(self) -> PropertyAlarmInstance29V2:
        return self.properties[PropertyAlarmInstance29V2.IID] # type: ignore[no-any-return]

    # 闹钟21
    def property_alarm_instance30_v2(self) -> PropertyAlarmInstance30V2:
        return self.properties[PropertyAlarmInstance30V2.IID] # type: ignore[no-any-return]

    # 闹钟22
    def property_alarm_instance31_v2(self) -> PropertyAlarmInstance31V2:
        return self.properties[PropertyAlarmInstance31V2.IID] # type: ignore[no-any-return]

    # 闹钟23
    def property_alarm_instance32_v2(self) -> PropertyAlarmInstance32V2:
        return self.properties[PropertyAlarmInstance32V2.IID] # type: ignore[no-any-return]

    # 闹钟24
    def property_alarm_instance33_v2(self) -> PropertyAlarmInstance33V2:
        return self.properties[PropertyAlarmInstance33V2.IID] # type: ignore[no-any-return]



