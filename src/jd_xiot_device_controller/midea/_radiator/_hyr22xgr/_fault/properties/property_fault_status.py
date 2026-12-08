from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 异常状态
class PropertyFaultStatus(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:fault-status:00000021:midea:hyr22xgr:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Fault Status"
        self.description["zh-CN"] = "异常状态"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "No Alarm",
            "zh-CN": "无异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Sensor Short Circuit Protection",
            "zh-CN": "传感器短路保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Sensor Open Circuit Protection",
            "zh-CN": "传感器开路保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Over-temperature Protection",
            "zh-CN": "高温保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Tilt Alarm",
            "zh-CN": "倾倒报警",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "PTC Position Detection Abnormal",
            "zh-CN": "PTC位置检测异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Communication Fault between Main Board and Power Board",
            "zh-CN": "主控板与电源板通信故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Power Cord NTC Short Circuit Protection",
            "zh-CN": "电源线NTC短路保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Power Cord NTC Open Circuit Protection",
            "zh-CN": "电源线NTC开路保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Power Cord NTC Over-temperature Protection",
            "zh-CN": "电源线NTC高温保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Motor Fault",
            "zh-CN": "电机故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Humidifier NTC Short Circuit Protection",
            "zh-CN": "加湿NTC短路保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 16, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Humidifier NTC Open Circuit Protection",
            "zh-CN": "加湿NTC开路保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 17, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Humidifier NTC (Fixed Resistor) Failure Protection",
            "zh-CN": "加湿NTC（固定阻值）失效保护",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 18, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Gyroscope Communication Fault",
            "zh-CN": "陀螺仪通讯故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 19, description = desc_14))

        self.constraint_value = ValueList(value_list)


