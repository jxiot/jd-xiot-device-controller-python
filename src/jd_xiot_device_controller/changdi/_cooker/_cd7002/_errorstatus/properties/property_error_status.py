from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController



# 异常状态
class PropertyErrorStatus(PropertyController[int]):
    IID: int = 1
    TYPE: str = "urn:jd-spec:property:error-status:00000020:changdi:cd7002:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=True, writable=False, notifiable=True),
            fmt = DataFormat.UINT8
        )
        self.description["en-US"] = "Error Status"
        self.description["zh-CN"] = "异常状态"

        value_list: list[ValueDefinition[int]] = []
        desc_0: Dict[str, str] = {
            "en-US": "Normal",
            "zh-CN": "正常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 0, description = desc_0))

        desc_1: Dict[str, str] = {
            "en-US": "Motor Overheating",
            "zh-CN": "电机过热",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 1, description = desc_1))

        desc_2: Dict[str, str] = {
            "en-US": "Weighing Module Malfunction",
            "zh-CN": "称重模块损坏",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 2, description = desc_2))

        desc_3: Dict[str, str] = {
            "en-US": "Communication Anomaly",
            "zh-CN": "通信异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 3, description = desc_3))

        desc_4: Dict[str, str] = {
            "en-US": "Microswitch Malfunction",
            "zh-CN": "微动开关异常",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 4, description = desc_4))

        desc_5: Dict[str, str] = {
            "en-US": "Bowl Not Properly Positioned",
            "zh-CN": "搅拌碗未就位",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 5, description = desc_5))

        desc_6: Dict[str, str] = {
            "en-US": "Attempting to Run Another Program While Operating",
            "zh-CN": "运行中欲运行其他程序",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 6, description = desc_6))

        desc_7: Dict[str, str] = {
            "en-US": "Parameters Not Set Before Starting",
            "zh-CN": "未设置参数即开始",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 7, description = desc_7))

        desc_8: Dict[str, str] = {
            "en-US": "Weighing Overload",
            "zh-CN": "称重超重",
        }
        value_list.append(ValueDefinition(fmt = DataFormat.UINT8, raw_value = 8, description = desc_8))

        self.constraint_value = ValueList(value_list)


