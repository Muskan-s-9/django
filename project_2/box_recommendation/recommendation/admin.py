from django.contrib import admin
from .models import Product, Box, Order, OrderItem


class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "length", "width", "height", "weight")

class BoxAdmin(admin.ModelAdmin):
    list_display = ("name", "length", "width", "height", "max_weight", "cost")

class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "created_at")

class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("order", "product", "quantity")

admin.site.register(Product, ProductAdmin)
admin.site.register(Box, BoxAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem, OrderItemAdmin)
