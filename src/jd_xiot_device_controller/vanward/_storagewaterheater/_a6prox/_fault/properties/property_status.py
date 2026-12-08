from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 异常状态
class PropertyStatus(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd:property:status:00502a01:vanward:a6prox:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Abnormal Status"
        self.description["zh-CN"] = "异常状态"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "No Fault",
            "zh-CN": "无故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Leakage Fault",
            "zh-CN": "漏电故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Inner Tank Heating Tube Dry Burn Fault",
            "zh-CN": "内胆发热管干烧故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Inner Tank Sensor Open/Short Circuit Fault",
            "zh-CN": "内胆传感器开短路故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Inner Tank Overtemperature Fault",
            "zh-CN": "内胆超温故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Inlet Water Temperature Sensor Open/Short Circuit Fault",
            "zh-CN": "进水温度传感器开短路故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Mixed Water Temperature Sensor Open/Short Circuit Fault",
            "zh-CN": "混水温度传感器开短路故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Outlet Water Temperature Sensor Open/Short Circuit Fault",
            "zh-CN": "出水温度传感器开短路故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Outlet Overtemperature Fault",
            "zh-CN": "出水超温故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Instant Heating Cup Overtemperature Fault",
            "zh-CN": "即热杯超温故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Serial Communication Fault",
            "zh-CN": "串口通信故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Ground Wire Live or Neutral/Live Wire Reversed Fault",
            "zh-CN": "地线带电或零火线反接故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Relay Fault",
            "zh-CN": " 继电器故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Zero-Crossing Circuit Fault",
            "zh-CN": "过零电路故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Water Flow Sensor Fault",
            "zh-CN": "水流量传感器故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_14))

        desc_15: Dict[str, str] = {
            "en-US": "Plug Overtemperature Fault",
            "zh-CN": "插头超温故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 15, description = desc_15))

        self.constraint_value = ValueList(value_list)


