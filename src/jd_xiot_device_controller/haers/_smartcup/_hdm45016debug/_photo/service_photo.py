from jd_xiot_core.spec.typedef.definition.urn.service_type import ServiceType
from jd_xiot_core.support.typedef.controller.service_controller import ServiceController



from .properties.property_image_url import PropertyImageUrl
from .properties.property_text_description import PropertyTextDescription
from .properties.property_url import PropertyUrl

# 图片
class ServicePhoto(ServiceController):
    IID: int = 1003
    TYPE: str = "urn:jd-spec:service:photo:00000003:haers:hdm_450_16_debug:1"

    def __init__(self):
        super().__init__(self.IID, ServiceType(string = self.TYPE))

        self.description["en-US"] = "Photo Service"
        self.description["zh-CN"] = "图片"

        self.properties[PropertyImageUrl.IID] = PropertyImageUrl()
        self.properties[PropertyTextDescription.IID] = PropertyTextDescription()
        self.properties[PropertyUrl.IID] = PropertyUrl()



    # 照片
    def property_image_url(self) -> PropertyImageUrl:
        return self.properties[PropertyImageUrl.IID] # type: ignore[no-any-return]

    # 文本描述
    def property_text_description(self) -> PropertyTextDescription:
        return self.properties[PropertyTextDescription.IID] # type: ignore[no-any-return]

    # 轮播图片地址
    def property_url(self) -> PropertyUrl:
        return self.properties[PropertyUrl.IID] # type: ignore[no-any-return]



