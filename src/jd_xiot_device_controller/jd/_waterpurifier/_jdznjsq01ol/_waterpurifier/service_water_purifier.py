from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_start_washing import ActionStartWashing
from .actions.action_stop_washing import ActionStopWashing

from .events.event_water_finished import EventWaterFinished
from .events.event_exception_occurred import EventExceptionOccurred

from .properties.property_status import PropertyStatus
from .properties.property_single_clean_water import PropertySingleCleanWater
from .properties.property_single_clean_water_time import PropertySingleCleanWaterTime
from .properties.property_tds_out import PropertyTdsOut
from .properties.property_exception import PropertyException
from .properties.property_name import PropertyName

# 净水
class ServiceWaterPurifier(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:water-purifier:00000027:jd:jdznjsq01ol:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Water Purifier"
        self.description["zh-CN"] = "净水"

        self.properties[PropertyStatus.IID] = PropertyStatus()
        self.properties[PropertySingleCleanWater.IID] = PropertySingleCleanWater()
        self.properties[PropertySingleCleanWaterTime.IID] = PropertySingleCleanWaterTime()
        self.properties[PropertyTdsOut.IID] = PropertyTdsOut()
        self.properties[PropertyException.IID] = PropertyException()
        self.properties[PropertyName.IID] = PropertyName()

        self.actions[ActionStartWashing.IID] = ActionStartWashing()
        self.actions[ActionStopWashing.IID] = ActionStopWashing()

        self.events[EventWaterFinished.IID] = EventWaterFinished()
        self.events[EventExceptionOccurred.IID] = EventExceptionOccurred()

    # 设备状态
    def property_status(self) -> PropertyStatus:
        return self.properties[PropertyStatus.IID] # type: ignore[no-any-return]

    # 单次净水量
    def property_single_clean_water(self) -> PropertySingleCleanWater:
        return self.properties[PropertySingleCleanWater.IID] # type: ignore[no-any-return]

    # 单次净水时长
    def property_single_clean_water_time(self) -> PropertySingleCleanWaterTime:
        return self.properties[PropertySingleCleanWaterTime.IID] # type: ignore[no-any-return]

    # 出水TDS值
    def property_tds_out(self) -> PropertyTdsOut:
        return self.properties[PropertyTdsOut.IID] # type: ignore[no-any-return]

    # 异常
    def property_exception(self) -> PropertyException:
        return self.properties[PropertyException.IID] # type: ignore[no-any-return]

    # 名称
    def property_name(self) -> PropertyName:
        return self.properties[PropertyName.IID] # type: ignore[no-any-return]


    # 开始冲洗
    def action_start_washing(self) -> ActionStartWashing:
        return self.actions[ActionStartWashing.IID] # type: ignore[no-any-return]

    # 停止冲洗
    def action_stop_washing(self) -> ActionStopWashing:
        return self.actions[ActionStopWashing.IID] # type: ignore[no-any-return]


    # 结束用水
    def event_water_finished(self) -> EventWaterFinished:
        return self.events[EventWaterFinished.IID] # type: ignore[no-any-return]

    # 发生异常
    def event_exception_occurred(self) -> EventExceptionOccurred:
        return self.events[EventExceptionOccurred.IID] # type: ignore[no-any-return]

