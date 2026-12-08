from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_backrest_adjustment import ActionBackrestAdjustment
from .actions.action_leg_adjustment import ActionLegAdjustment
from .actions.action_adjust_all import ActionAdjustAll
from .actions.action_save_movie_mode import ActionSaveMovieMode


from .properties.property_mode3 import PropertyMode3
from .properties.property_adjustment import PropertyAdjustment
from .properties.property_on import PropertyOn
from .properties.property_yoga import PropertyYoga
from .properties.property_mode10 import PropertyMode10

# 床垫
class ServiceBasicAdjustment(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:basic-adjustment:00007801:luffabenz:luffabenz-xpro:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Mattress"
        self.description["zh-CN"] = "床垫"

        self.properties[PropertyMode3.IID] = PropertyMode3()
        self.properties[PropertyAdjustment.IID] = PropertyAdjustment()
        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyYoga.IID] = PropertyYoga()
        self.properties[PropertyMode10.IID] = PropertyMode10()

        self.actions[ActionBackrestAdjustment.IID] = ActionBackrestAdjustment()
        self.actions[ActionLegAdjustment.IID] = ActionLegAdjustment()
        self.actions[ActionAdjustAll.IID] = ActionAdjustAll()
        self.actions[ActionSaveMovieMode.IID] = ActionSaveMovieMode()


    # 模式
    def property_mode3(self) -> PropertyMode3:
        return self.properties[PropertyMode3.IID] # type: ignore[no-any-return]

    # 方向调节
    def property_adjustment(self) -> PropertyAdjustment:
        return self.properties[PropertyAdjustment.IID] # type: ignore[no-any-return]

    # 童锁
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 瑜伽
    def property_yoga(self) -> PropertyYoga:
        return self.properties[PropertyYoga.IID] # type: ignore[no-any-return]

    # 模式收藏
    def property_mode10(self) -> PropertyMode10:
        return self.properties[PropertyMode10.IID] # type: ignore[no-any-return]


    # 背部调节
    def action_backrest_adjustment(self) -> ActionBackrestAdjustment:
        return self.actions[ActionBackrestAdjustment.IID] # type: ignore[no-any-return]

    # 腿部调节
    def action_leg_adjustment(self) -> ActionLegAdjustment:
        return self.actions[ActionLegAdjustment.IID] # type: ignore[no-any-return]

    # 全部调节
    def action_adjust_all(self) -> ActionAdjustAll:
        return self.actions[ActionAdjustAll.IID] # type: ignore[no-any-return]

    # 保存模式
    def action_save_movie_mode(self) -> ActionSaveMovieMode:
        return self.actions[ActionSaveMovieMode.IID] # type: ignore[no-any-return]


