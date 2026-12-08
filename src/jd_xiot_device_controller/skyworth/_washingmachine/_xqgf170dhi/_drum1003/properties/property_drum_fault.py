from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 下筒故障类型
class PropertyDrumFault(PropertyController[int]):
    IID: int = 2
    TYPE: str = "urn:jd-spec:property:drum-fault:00007f0c:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Lower Drum Fault"
        self.description["zh-CN"] = "下筒故障类型"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "No Fault",
            "zh-CN": "无故障",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Door Lock Abnormal",
            "zh-CN": "门锁异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Water Inlet Abnormal",
            "zh-CN": "进水异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Drainage Abnormal",
            "zh-CN": "排水异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Water Level Sensor Abnormal",
            "zh-CN": "水位传感器异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Overflow Abnormal",
            "zh-CN": "溢水异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Wash Heater Abnormal",
            "zh-CN": "洗涤加热管异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Water Temperature Sensor Abnormal",
            "zh-CN": "水温传感器异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Dryer Inlet NTC Abnormal",
            "zh-CN": "烘干进风口NTC异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_8))

        desc_9: Dict[str, str] = {
            "en-US": "Dryer Outlet NTC Abnormal",
            "zh-CN": "烘干出风口NTC异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 9, description = desc_9))

        desc_10: Dict[str, str] = {
            "en-US": "Dryer Heater Abnormal",
            "zh-CN": "烘干加热管异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 10, description = desc_10))

        desc_11: Dict[str, str] = {
            "en-US": "Dryer Fan Abnormal",
            "zh-CN": "烘干风机异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 11, description = desc_11))

        desc_12: Dict[str, str] = {
            "en-US": "Unbalance Alarm",
            "zh-CN": "不平衡报警",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 12, description = desc_12))

        desc_13: Dict[str, str] = {
            "en-US": "Motor Driver Board Communication Abnormal",
            "zh-CN": "电机驱动板通讯异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 13, description = desc_13))

        desc_14: Dict[str, str] = {
            "en-US": "Motor Abnormal",
            "zh-CN": "电机异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 14, description = desc_14))

        self.constraint_value = ValueList(value_list)


