from typing import Optional, Dict

from jd_xiot_core.spec.typedef.definition.property.access import Access
from jd_xiot_core.spec.typedef.definition.property.data.data_format import DataFormat
from jd_xiot_core.spec.typedef.definition.property.data.value.vcombination import Vcombination
from jd_xiot_core.spec.typedef.definition.property.value_range import ValueRange
from jd_xiot_core.spec.typedef.definition.property.value_list import ValueList
from jd_xiot_core.spec.typedef.definition.property.value_definition import ValueDefinition
from jd_xiot_core.spec.typedef.definition.urn.property_type import PropertyType
from jd_xiot_core.support.typedef.controller.property_controller import PropertyController

from .property_operation_type_v2 import PropertyOperationTypeV2
from .property_operation_id_v2 import PropertyOperationIdV2
from .property_operation_value_v2 import PropertyOperationValueV2
from .property_status_v2 import PropertyStatusV2
from .property_r_description_v2 import PropertyRDescriptionV2

class PropertyOperationResultV2Value:
    property_operation_type: PropertyOperationTypeV2 = PropertyOperationTypeV2()
    property_operation_id: PropertyOperationIdV2 = PropertyOperationIdV2()
    property_operation_value: PropertyOperationValueV2 = PropertyOperationValueV2()
    property_status: PropertyStatusV2 = PropertyStatusV2()
    property_r_description: PropertyRDescriptionV2 = PropertyRDescriptionV2()

    def __init__(self, value: Optional[Dict[int, object]]) -> None:
        if value is not None:
            self.property_operation_type.put_value(value[PropertyOperationTypeV2.IID])
            self.property_operation_id.put_value(value[PropertyOperationIdV2.IID])
            self.property_operation_value.put_value(value[PropertyOperationValueV2.IID])
            self.property_status.put_value(value[PropertyStatusV2.IID])
            self.property_r_description.put_value(value[PropertyRDescriptionV2.IID])
        return

    def to_map(self) -> Dict[int, object]:
        _map: Dict[int, object] = {
            PropertyOperationTypeV2.IID: self.property_operation_type.get_value(),
            PropertyOperationIdV2.IID: self.property_operation_id.get_value(),
            PropertyOperationValueV2.IID: self.property_operation_value.get_value(),
            PropertyStatusV2.IID: self.property_status.get_value(),
            PropertyRDescriptionV2.IID: self.property_r_description.get_value(),
        }
        return _map

# 操作结果
class PropertyOperationResultV2(PropertyController[PropertyOperationResultV2Value]):
    IID: int = 12
    TYPE: str = "urn:jd-spec:property:operation-result:00001c3a:jd:jdzhp02qs:1"

    def __init__(self):
        super().__init__(
            iid = self.IID,
            type_ = PropertyType(string = self.TYPE),
            access = Access(readable=False, writable=False, notifiable=False),
            fmt = DataFormat.COMBINATION
        )
        self.description["en-US"] = "operation-result"
        self.description["zh-CN"] = "操作结果"



    def to_map(self, value: Optional[PropertyOperationResultV2Value]) -> Dict[int, object]:
        if value is not None:
            return value.to_map()
        return {}
