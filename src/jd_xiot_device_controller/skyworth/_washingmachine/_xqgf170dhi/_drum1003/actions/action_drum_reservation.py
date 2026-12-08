from typing import Optional, Dict

from jd_xiot_core.support.typedef.controller.operator.action_invoker_wrapper import ActionInvokerWrapper
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation
from jd_xiot_core.spec.typedef.definition.urn.action_type import ActionType
from jd_xiot_core.support.typedef.controller.action_controller import ActionController

from ..properties.property_reservation_time import PropertyReservationTime


import logging

_LOGGER = logging.getLogger(__name__)

# 下筒预约
class ActionDrumReservation(ActionController):
    IID: int = 4
    TYPE: str = "urn:jd-spec:action:drum-reservation:00007f33:skyworth:xqgf170dhi:1"

    def __init__(self):
        super().__init__(self.IID, ActionType(string = self.TYPE))
        self.description["en-US"] = "Lower Reservation"
        self.description["zh-CN"] = "下筒预约"


    # 执行 Action 调用
    async def invoke(self, property_reservation_time: Optional[int]):
        arguments: Dict[int, ArgumentOperation] = {}

        if property_reservation_time is None:
            raise ValueError("参数property_reservation_time不能为空")
        arguments[PropertyReservationTime.IID] = ArgumentOperation(piid = PropertyReservationTime.IID, value = property_reservation_time)

        invocation: Optional[ActionInvokerWrapper] = self.invoker
        if invocation is None:
            raise ValueError("invoker is None")

        await invocation.call(self.iid, arguments)
