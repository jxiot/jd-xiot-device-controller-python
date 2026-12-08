from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_start_time1 import PropertyStartTime1
from .properties.property_duration2 import PropertyDuration2
from .properties.property_on3 import PropertyOn3
from .properties.property_start_time4 import PropertyStartTime4
from .properties.property_duration5 import PropertyDuration5
from .properties.property_on6 import PropertyOn6
from .properties.property_start_time7 import PropertyStartTime7
from .properties.property_duration8 import PropertyDuration8
from .properties.property_on9 import PropertyOn9
from .properties.property_start_time10 import PropertyStartTime10
from .properties.property_duration11 import PropertyDuration11
from .properties.property_on12 import PropertyOn12
from .properties.property_start_time13 import PropertyStartTime13
from .properties.property_duration14 import PropertyDuration14
from .properties.property_on15 import PropertyOn15
from .properties.property_start_time16 import PropertyStartTime16
from .properties.property_duration17 import PropertyDuration17
from .properties.property_on18 import PropertyOn18
from .properties.property_start_time19 import PropertyStartTime19
from .properties.property_duration20 import PropertyDuration20
from .properties.property_on21 import PropertyOn21
from .properties.property_start_time22 import PropertyStartTime22
from .properties.property_duration23 import PropertyDuration23
from .properties.property_on24 import PropertyOn24
from .properties.property_start_time25 import PropertyStartTime25
from .properties.property_duration26 import PropertyDuration26
from .properties.property_on27 import PropertyOn27
from .properties.property_on28 import PropertyOn28

# 设备定时
class ServiceDeviceTimer(ServiceController):
    IID: int = 1004
    TYPE: str = "urn:shinva:service:device-timer:0000dd01:shinva:space-y-d60-n1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Device Timer"
        self.description["zh-CN"] = "设备定时"

        self.properties[PropertyStartTime1.IID] = PropertyStartTime1()
        self.properties[PropertyDuration2.IID] = PropertyDuration2()
        self.properties[PropertyOn3.IID] = PropertyOn3()
        self.properties[PropertyStartTime4.IID] = PropertyStartTime4()
        self.properties[PropertyDuration5.IID] = PropertyDuration5()
        self.properties[PropertyOn6.IID] = PropertyOn6()
        self.properties[PropertyStartTime7.IID] = PropertyStartTime7()
        self.properties[PropertyDuration8.IID] = PropertyDuration8()
        self.properties[PropertyOn9.IID] = PropertyOn9()
        self.properties[PropertyStartTime10.IID] = PropertyStartTime10()
        self.properties[PropertyDuration11.IID] = PropertyDuration11()
        self.properties[PropertyOn12.IID] = PropertyOn12()
        self.properties[PropertyStartTime13.IID] = PropertyStartTime13()
        self.properties[PropertyDuration14.IID] = PropertyDuration14()
        self.properties[PropertyOn15.IID] = PropertyOn15()
        self.properties[PropertyStartTime16.IID] = PropertyStartTime16()
        self.properties[PropertyDuration17.IID] = PropertyDuration17()
        self.properties[PropertyOn18.IID] = PropertyOn18()
        self.properties[PropertyStartTime19.IID] = PropertyStartTime19()
        self.properties[PropertyDuration20.IID] = PropertyDuration20()
        self.properties[PropertyOn21.IID] = PropertyOn21()
        self.properties[PropertyStartTime22.IID] = PropertyStartTime22()
        self.properties[PropertyDuration23.IID] = PropertyDuration23()
        self.properties[PropertyOn24.IID] = PropertyOn24()
        self.properties[PropertyStartTime25.IID] = PropertyStartTime25()
        self.properties[PropertyDuration26.IID] = PropertyDuration26()
        self.properties[PropertyOn27.IID] = PropertyOn27()
        self.properties[PropertyOn28.IID] = PropertyOn28()



    # 定时1开始时间
    def property_start_time1(self) -> PropertyStartTime1:
        return self.properties[PropertyStartTime1.IID] # type: ignore[no-any-return]

    # 定时1消毒时长
    def property_duration2(self) -> PropertyDuration2:
        return self.properties[PropertyDuration2.IID] # type: ignore[no-any-return]

    # 定时1开关
    def property_on3(self) -> PropertyOn3:
        return self.properties[PropertyOn3.IID] # type: ignore[no-any-return]

    # 定时2开始时间
    def property_start_time4(self) -> PropertyStartTime4:
        return self.properties[PropertyStartTime4.IID] # type: ignore[no-any-return]

    # 定时2消毒时长
    def property_duration5(self) -> PropertyDuration5:
        return self.properties[PropertyDuration5.IID] # type: ignore[no-any-return]

    # 定时2开关
    def property_on6(self) -> PropertyOn6:
        return self.properties[PropertyOn6.IID] # type: ignore[no-any-return]

    # 定时3开始时间
    def property_start_time7(self) -> PropertyStartTime7:
        return self.properties[PropertyStartTime7.IID] # type: ignore[no-any-return]

    # 定时3消毒时长
    def property_duration8(self) -> PropertyDuration8:
        return self.properties[PropertyDuration8.IID] # type: ignore[no-any-return]

    # 定时3开关
    def property_on9(self) -> PropertyOn9:
        return self.properties[PropertyOn9.IID] # type: ignore[no-any-return]

    # 定时4开始时间
    def property_start_time10(self) -> PropertyStartTime10:
        return self.properties[PropertyStartTime10.IID] # type: ignore[no-any-return]

    # 定时4消毒时长
    def property_duration11(self) -> PropertyDuration11:
        return self.properties[PropertyDuration11.IID] # type: ignore[no-any-return]

    # 定时4开关
    def property_on12(self) -> PropertyOn12:
        return self.properties[PropertyOn12.IID] # type: ignore[no-any-return]

    # 定时5开始时间
    def property_start_time13(self) -> PropertyStartTime13:
        return self.properties[PropertyStartTime13.IID] # type: ignore[no-any-return]

    # 定时5消毒时长
    def property_duration14(self) -> PropertyDuration14:
        return self.properties[PropertyDuration14.IID] # type: ignore[no-any-return]

    # 定时5开关
    def property_on15(self) -> PropertyOn15:
        return self.properties[PropertyOn15.IID] # type: ignore[no-any-return]

    # 定时6开始时间
    def property_start_time16(self) -> PropertyStartTime16:
        return self.properties[PropertyStartTime16.IID] # type: ignore[no-any-return]

    # 定时6消毒时长
    def property_duration17(self) -> PropertyDuration17:
        return self.properties[PropertyDuration17.IID] # type: ignore[no-any-return]

    # 定时6开关
    def property_on18(self) -> PropertyOn18:
        return self.properties[PropertyOn18.IID] # type: ignore[no-any-return]

    # 定时7开始时间
    def property_start_time19(self) -> PropertyStartTime19:
        return self.properties[PropertyStartTime19.IID] # type: ignore[no-any-return]

    # 定时7消毒时长
    def property_duration20(self) -> PropertyDuration20:
        return self.properties[PropertyDuration20.IID] # type: ignore[no-any-return]

    # 定时7开关
    def property_on21(self) -> PropertyOn21:
        return self.properties[PropertyOn21.IID] # type: ignore[no-any-return]

    # 定时8开始时间
    def property_start_time22(self) -> PropertyStartTime22:
        return self.properties[PropertyStartTime22.IID] # type: ignore[no-any-return]

    # 定时8消毒时长
    def property_duration23(self) -> PropertyDuration23:
        return self.properties[PropertyDuration23.IID] # type: ignore[no-any-return]

    # 定时8开关
    def property_on24(self) -> PropertyOn24:
        return self.properties[PropertyOn24.IID] # type: ignore[no-any-return]

    # 定时9开始时间
    def property_start_time25(self) -> PropertyStartTime25:
        return self.properties[PropertyStartTime25.IID] # type: ignore[no-any-return]

    # 定时9消毒时长
    def property_duration26(self) -> PropertyDuration26:
        return self.properties[PropertyDuration26.IID] # type: ignore[no-any-return]

    # 定时9开关
    def property_on27(self) -> PropertyOn27:
        return self.properties[PropertyOn27.IID] # type: ignore[no-any-return]

    # 定时总开关
    def property_on28(self) -> PropertyOn28:
        return self.properties[PropertyOn28.IID] # type: ignore[no-any-return]



