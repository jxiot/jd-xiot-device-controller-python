from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_defog_switch import PropertyDefogSwitch
from .properties.property_defog_scene_mode import PropertyDefogSceneMode
from .properties.property_defog_duration import PropertyDefogDuration

# 浴室柜
class ServiceBathroomCabinet(ServiceController):
    IID: int = 1002
    TYPE: str = "urn:jd-spec:service:bathroom-cabinet:00000002:jingheng:6888:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Bathroom Cabinet"
        self.description["zh-CN"] = "浴室柜"

        self.properties[PropertyDefogSwitch.IID] = PropertyDefogSwitch()
        self.properties[PropertyDefogSceneMode.IID] = PropertyDefogSceneMode()
        self.properties[PropertyDefogDuration.IID] = PropertyDefogDuration()



    # 除雾开关
    def property_defog_switch(self) -> PropertyDefogSwitch:
        return self.properties[PropertyDefogSwitch.IID] # type: ignore[no-any-return]

    # 除雾模式
    def property_defog_scene_mode(self) -> PropertyDefogSceneMode:
        return self.properties[PropertyDefogSceneMode.IID] # type: ignore[no-any-return]

    # 除雾时长
    def property_defog_duration(self) -> PropertyDefogDuration:
        return self.properties[PropertyDefogDuration.IID] # type: ignore[no-any-return]



