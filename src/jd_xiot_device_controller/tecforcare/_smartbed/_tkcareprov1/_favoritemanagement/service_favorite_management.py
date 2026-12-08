from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_save_favorite import ActionSaveFavorite
from .actions.action_recall_favorite import ActionRecallFavorite


from .properties.property_name1 import PropertyName1
from .properties.property_name2 import PropertyName2
from .properties.property_index import PropertyIndex

# 收藏管理
class ServiceFavoriteManagement(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:favorite-management:00007c03:tecforcare:tk_care_pro_v1:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Favorite Management"
        self.description["zh-CN"] = "收藏管理"

        self.properties[PropertyName1.IID] = PropertyName1()
        self.properties[PropertyName2.IID] = PropertyName2()
        self.properties[PropertyIndex.IID] = PropertyIndex()

        self.actions[ActionSaveFavorite.IID] = ActionSaveFavorite()
        self.actions[ActionRecallFavorite.IID] = ActionRecallFavorite()


    # 收藏名称1
    def property_name1(self) -> PropertyName1:
        return self.properties[PropertyName1.IID] # type: ignore[no-any-return]

    # 收藏名称2
    def property_name2(self) -> PropertyName2:
        return self.properties[PropertyName2.IID] # type: ignore[no-any-return]

    # 收藏位
    def property_index(self) -> PropertyIndex:
        return self.properties[PropertyIndex.IID] # type: ignore[no-any-return]


    # 收藏当前模式
    def action_save_favorite(self) -> ActionSaveFavorite:
        return self.actions[ActionSaveFavorite.IID] # type: ignore[no-any-return]

    # 调用收藏
    def action_recall_favorite(self) -> ActionRecallFavorite:
        return self.actions[ActionRecallFavorite.IID] # type: ignore[no-any-return]


