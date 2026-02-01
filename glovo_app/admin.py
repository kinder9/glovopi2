from django.contrib import admin
from .models import (
    UserProfile, Category, Store, Contact, Address,
    StoreMenu, Product, Order, CourierProduct, Review
)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "role", "phone_number")
    list_filter = ("role",)
    search_fields = ("username", "first_name", "last_name")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "category_name")


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ("store_name", "category", "owner", "created_date")
    list_filter = ("category",)
    search_fields = ("store_name",)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("contact_name", "contact_number", "store")


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ("address_name", "store")


@admin.register(StoreMenu)
class StoreMenuAdmin(admin.ModelAdmin):
    list_display = ("menu_name", "store")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("product_name", "store_menu", "price", "quantity")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("client", "products", "status", "courier", "created_at")
    list_filter = ("status",)


@admin.register(CourierProduct)
class CourierProductAdmin(admin.ModelAdmin):
    list_display = ("user", "current_orders", "courier_status")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("client", "courier", "rating", "created_date")
