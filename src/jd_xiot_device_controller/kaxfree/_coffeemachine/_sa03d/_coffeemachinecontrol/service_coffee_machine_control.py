from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController

from .actions.action_start_making import ActionStartMaking
from .actions.action_cancel_making import ActionCancelMaking
from .actions.action_brewer_small_clean import ActionBrewerSmallClean
from .actions.action_frother_small_clean import ActionFrotherSmallClean


from .properties.property_on import PropertyOn
from .properties.property_standby_switch import PropertyStandbySwitch
from .properties.property_total_cups_made import PropertyTotalCupsMade
from .properties.property_total_cleaning_score import PropertyTotalCleaningScore
from .properties.property_brewer_clean__level import PropertyBrewerClean_level
from .properties.property_descaling_level import PropertyDescalingLevel
from .properties.property_frother_clean_level import PropertyFrotherCleanLevel
from .properties.property_operation_status import PropertyOperationStatus
from .properties.property_beverage_mode import PropertyBeverageMode
from .properties.property_beverage_concentration import PropertyBeverageConcentration
from .properties.property_extra_espresso_shot import PropertyExtraEspressoShot
from .properties.property_cup_mode import PropertyCupMode
from .properties.property_status import PropertyStatus
from .properties.property_mode import PropertyMode

# 咖啡机
class ServiceCoffeeMachineControl(ServiceController):
    IID: int = 1001
    TYPE: str = "urn:jd-spec:service:coffee-machine-control:00000001:kaxfree:sa03d:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Coffee Machine Control"
        self.description["zh-CN"] = "咖啡机"

        self.properties[PropertyOn.IID] = PropertyOn()
        self.properties[PropertyStandbySwitch.IID] = PropertyStandbySwitch()
        self.properties[PropertyTotalCupsMade.IID] = PropertyTotalCupsMade()
        self.properties[PropertyTotalCleaningScore.IID] = PropertyTotalCleaningScore()
        self.properties[PropertyBrewerClean_level.IID] = PropertyBrewerClean_level()
        self.properties[PropertyDescalingLevel.IID] = PropertyDescalingLevel()
        self.properties[PropertyFrotherCleanLevel.IID] = PropertyFrotherCleanLevel()
        self.properties[PropertyOperationStatus.IID] = PropertyOperationStatus()
        self.properties[PropertyBeverageMode.IID] = PropertyBeverageMode()
        self.properties[PropertyBeverageConcentration.IID] = PropertyBeverageConcentration()
        self.properties[PropertyExtraEspressoShot.IID] = PropertyExtraEspressoShot()
        self.properties[PropertyCupMode.IID] = PropertyCupMode()
        self.properties[PropertyStatus.IID] = PropertyStatus()
        self.properties[PropertyMode.IID] = PropertyMode()

        self.actions[ActionStartMaking.IID] = ActionStartMaking()
        self.actions[ActionCancelMaking.IID] = ActionCancelMaking()
        self.actions[ActionBrewerSmallClean.IID] = ActionBrewerSmallClean()
        self.actions[ActionFrotherSmallClean.IID] = ActionFrotherSmallClean()


    # 开关
    def property_on(self) -> PropertyOn:
        return self.properties[PropertyOn.IID] # type: ignore[no-any-return]

    # 待机
    def property_standby_switch(self) -> PropertyStandbySwitch:
        return self.properties[PropertyStandbySwitch.IID] # type: ignore[no-any-return]

    # 已制作总杯数
    def property_total_cups_made(self) -> PropertyTotalCupsMade:
        return self.properties[PropertyTotalCupsMade.IID] # type: ignore[no-any-return]

    # 总清洁状态
    def property_total_cleaning_score(self) -> PropertyTotalCleaningScore:
        return self.properties[PropertyTotalCleaningScore.IID] # type: ignore[no-any-return]

    # 冲泡器清洁状态
    def property_brewer_clean__level(self) -> PropertyBrewerClean_level:
        return self.properties[PropertyBrewerClean_level.IID] # type: ignore[no-any-return]

    # 除垢清洁状态
    def property_descaling_level(self) -> PropertyDescalingLevel:
        return self.properties[PropertyDescalingLevel.IID] # type: ignore[no-any-return]

    # 奶沫器清洁状态
    def property_frother_clean_level(self) -> PropertyFrotherCleanLevel:
        return self.properties[PropertyFrotherCleanLevel.IID] # type: ignore[no-any-return]

    # 运行状态
    def property_operation_status(self) -> PropertyOperationStatus:
        return self.properties[PropertyOperationStatus.IID] # type: ignore[no-any-return]

    # 饮品模式
    def property_beverage_mode(self) -> PropertyBeverageMode:
        return self.properties[PropertyBeverageMode.IID] # type: ignore[no-any-return]

    # 饮品浓度
    def property_beverage_concentration(self) -> PropertyBeverageConcentration:
        return self.properties[PropertyBeverageConcentration.IID] # type: ignore[no-any-return]

    # 浓缩添加
    def property_extra_espresso_shot(self) -> PropertyExtraEspressoShot:
        return self.properties[PropertyExtraEspressoShot.IID] # type: ignore[no-any-return]

    # 杯量
    def property_cup_mode(self) -> PropertyCupMode:
        return self.properties[PropertyCupMode.IID] # type: ignore[no-any-return]

    # 奶罐状态
    def property_status(self) -> PropertyStatus:
        return self.properties[PropertyStatus.IID] # type: ignore[no-any-return]

    # 冷热
    def property_mode(self) -> PropertyMode:
        return self.properties[PropertyMode.IID] # type: ignore[no-any-return]


    # 开始制作
    def action_start_making(self) -> ActionStartMaking:
        return self.actions[ActionStartMaking.IID] # type: ignore[no-any-return]

    # 取消制作
    def action_cancel_making(self) -> ActionCancelMaking:
        return self.actions[ActionCancelMaking.IID] # type: ignore[no-any-return]

    # 冲泡器小清洗
    def action_brewer_small_clean(self) -> ActionBrewerSmallClean:
        return self.actions[ActionBrewerSmallClean.IID] # type: ignore[no-any-return]

    # 奶沫器小清洗
    def action_frother_small_clean(self) -> ActionFrotherSmallClean:
        return self.actions[ActionFrotherSmallClean.IID] # type: ignore[no-any-return]


