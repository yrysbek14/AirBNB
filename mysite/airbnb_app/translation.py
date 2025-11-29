from .models import City, Service, Property
from modeltranslation.translator import TranslationOptions,register

@register(City)
class ProductTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Service)
class ProductTranslationOptions(TranslationOptions):
    fields = ('service_name',)

@register(Property)
class ProductTranslationOptions(TranslationOptions):
    fields = ('property_name', 'description',)