from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_time import PropertyTime
from .properties.property_on import PropertyOn
from .properties.property_enabled import PropertyEnabled
from .properties.property_countdown import PropertyCountdown
from .properties.property_timer110 import PropertyTimer110
from .properties.property_timer111 import PropertyTimer111
from .properties.property_timer112 import PropertyTimer112
from .properties.property_timer113 import PropertyTimer113
from .properties.property_timer114 import PropertyTimer114
from .properties.property_timer115 import PropertyTimer115
from .properties.property_timer116 import PropertyTimer116
from .properties.property_timer117 import PropertyTimer117
from .properties.property_timer118 import PropertyTimer118
from .properties.property_timer119 import PropertyTimer119
from .properties.property_timer120 import PropertyTimer120
from .properties.property_timer121 import PropertyTimer121
from .properties.property_timer122 import PropertyTimer122
from .properties.property_timer123 import PropertyTimer123
from .properties.property_timer124 import PropertyTimer124
from .properties.property_timer125 import PropertyTimer125
from .properties.property_timer126 import PropertyTimer126
from .properties.property_timer127 import PropertyTimer127
from .properties.property_timer128 import PropertyTimer128
from .properties.property_timer129 import PropertyTimer129
from .properties.property_timer130 import PropertyTimer130
from .properties.property_timer131 import PropertyTimer131
from .properties.property_timer132 import PropertyTimer132
from .properties.property_timer133 import PropertyTimer133
from .properties.property_countdown_timer import PropertyCountdownTimer

# 定时器
class ServiceTimer(ServiceController):
    IID: int = 6
    TYPE: str = "urn:jd-spec:service:timer:000007d6:frestec:kfr-35gw-j22bpd22-1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Timer"
        self.description["zh-CN"] = "定时器"

        self.properties[PropertyTime.IID] = PropertyTime()
        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyEnabled.IID] = PropertyEnabled()
        self.properties[PropertyCountdown.IID] = PropertyCountdown()
        self.properties[PropertyTimer110.IID] = PropertyTimer110()
        self.properties[PropertyTimer111.IID] = PropertyTimer111()
        self.properties[PropertyTimer112.IID] = PropertyTimer112()
        self.properties[PropertyTimer113.IID] = PropertyTimer113()
        self.properties[PropertyTimer114.IID] = PropertyTimer114()
        self.properties[PropertyTimer115.IID] = PropertyTimer115()
        self.properties[PropertyTimer116.IID] = PropertyTimer116()
        self.properties[PropertyTimer117.IID] = PropertyTimer117()
        self.properties[PropertyTimer118.IID] = PropertyTimer118()
        self.properties[PropertyTimer119.IID] = PropertyTimer119()
        self.properties[PropertyTimer120.IID] = PropertyTimer120()
        self.properties[PropertyTimer121.IID] = PropertyTimer121()
        self.properties[PropertyTimer122.IID] = PropertyTimer122()
        self.properties[PropertyTimer123.IID] = PropertyTimer123()
        self.properties[PropertyTimer124.IID] = PropertyTimer124()
        self.properties[PropertyTimer125.IID] = PropertyTimer125()
        self.properties[PropertyTimer126.IID] = PropertyTimer126()
        self.properties[PropertyTimer127.IID] = PropertyTimer127()
        self.properties[PropertyTimer128.IID] = PropertyTimer128()
        self.properties[PropertyTimer129.IID] = PropertyTimer129()
        self.properties[PropertyTimer130.IID] = PropertyTimer130()
        self.properties[PropertyTimer131.IID] = PropertyTimer131()
        self.properties[PropertyTimer132.IID] = PropertyTimer132()
        self.properties[PropertyTimer133.IID] = PropertyTimer133()
        self.properties[PropertyCountdownTimer.IID] = PropertyCountdownTimer()



    # 时间
    def property_time(self) -> PropertyTime:
        return self.properties[PropertyTime.IID] # type: ignore[no-any-return]

    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 启用/停用
    def property_enabled(self) -> PropertyEnabled:
        return self.properties[PropertyEnabled.IID] # type: ignore[no-any-return]

    # 倒计时
    def property_countdown(self) -> PropertyCountdown:
        return self.properties[PropertyCountdown.IID] # type: ignore[no-any-return]

    # 定时器1
    def property_timer110(self) -> PropertyTimer110:
        return self.properties[PropertyTimer110.IID] # type: ignore[no-any-return]

    # 定时器2
    def property_timer111(self) -> PropertyTimer111:
        return self.properties[PropertyTimer111.IID] # type: ignore[no-any-return]

    # 定时器3
    def property_timer112(self) -> PropertyTimer112:
        return self.properties[PropertyTimer112.IID] # type: ignore[no-any-return]

    # 定时器4
    def property_timer113(self) -> PropertyTimer113:
        return self.properties[PropertyTimer113.IID] # type: ignore[no-any-return]

    # 定时器5
    def property_timer114(self) -> PropertyTimer114:
        return self.properties[PropertyTimer114.IID] # type: ignore[no-any-return]

    # 定时器6
    def property_timer115(self) -> PropertyTimer115:
        return self.properties[PropertyTimer115.IID] # type: ignore[no-any-return]

    # 定时器7
    def property_timer116(self) -> PropertyTimer116:
        return self.properties[PropertyTimer116.IID] # type: ignore[no-any-return]

    # 定时器8
    def property_timer117(self) -> PropertyTimer117:
        return self.properties[PropertyTimer117.IID] # type: ignore[no-any-return]

    # 定时器9
    def property_timer118(self) -> PropertyTimer118:
        return self.properties[PropertyTimer118.IID] # type: ignore[no-any-return]

    # 定时器10
    def property_timer119(self) -> PropertyTimer119:
        return self.properties[PropertyTimer119.IID] # type: ignore[no-any-return]

    # 定时器11
    def property_timer120(self) -> PropertyTimer120:
        return self.properties[PropertyTimer120.IID] # type: ignore[no-any-return]

    # 定时器12
    def property_timer121(self) -> PropertyTimer121:
        return self.properties[PropertyTimer121.IID] # type: ignore[no-any-return]

    # 定时器13
    def property_timer122(self) -> PropertyTimer122:
        return self.properties[PropertyTimer122.IID] # type: ignore[no-any-return]

    # 定时器14
    def property_timer123(self) -> PropertyTimer123:
        return self.properties[PropertyTimer123.IID] # type: ignore[no-any-return]

    # 定时器15
    def property_timer124(self) -> PropertyTimer124:
        return self.properties[PropertyTimer124.IID] # type: ignore[no-any-return]

    # 定时器16
    def property_timer125(self) -> PropertyTimer125:
        return self.properties[PropertyTimer125.IID] # type: ignore[no-any-return]

    # 定时器17
    def property_timer126(self) -> PropertyTimer126:
        return self.properties[PropertyTimer126.IID] # type: ignore[no-any-return]

    # 定时器18
    def property_timer127(self) -> PropertyTimer127:
        return self.properties[PropertyTimer127.IID] # type: ignore[no-any-return]

    # 定时器19
    def property_timer128(self) -> PropertyTimer128:
        return self.properties[PropertyTimer128.IID] # type: ignore[no-any-return]

    # 定时器20
    def property_timer129(self) -> PropertyTimer129:
        return self.properties[PropertyTimer129.IID] # type: ignore[no-any-return]

    # 定时器21
    def property_timer130(self) -> PropertyTimer130:
        return self.properties[PropertyTimer130.IID] # type: ignore[no-any-return]

    # 定时器22
    def property_timer131(self) -> PropertyTimer131:
        return self.properties[PropertyTimer131.IID] # type: ignore[no-any-return]

    # 定时器23
    def property_timer132(self) -> PropertyTimer132:
        return self.properties[PropertyTimer132.IID] # type: ignore[no-any-return]

    # 定时器24
    def property_timer133(self) -> PropertyTimer133:
        return self.properties[PropertyTimer133.IID] # type: ignore[no-any-return]

    # 倒计时器
    def property_countdown_timer(self) -> PropertyCountdownTimer:
        return self.properties[PropertyCountdownTimer.IID] # type: ignore[no-any-return]



