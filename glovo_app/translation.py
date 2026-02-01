from .models import (Category, Store, Contact, Address,
                     StoreMenu, Product, Order, CourierProduct, Review)
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(Store)
class StoreTranslationOptions(TranslationOptions):
    fields = ('store_name', 'description',)


@register(Contact)
class ContactTranslationOptions(TranslationOptions):
    fields = ('contact_name',)


@register(Address)
class ContactTranslationOptions(TranslationOptions):
    fields = ('address_name',)


@register(StoreMenu)
class  StoreMenuTranslationOptions(TranslationOptions):
    fields = ('menu_name',)

@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name', 'product_descriptions',)

@register(Order)
class  OrderTranslationOptions(TranslationOptions):
    fields = ('status', 'delivery_address',)

@register(CourierProduct)
class  CourierProductTranslationOptions(TranslationOptions):
    fields = ('courier_status',)

@register(Review)
class  ReviewProductTranslationOptions(TranslationOptions):
    fields = ('text',)