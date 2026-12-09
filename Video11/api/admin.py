from django.contrib import admin
from api.models import Order, OrderItem, User, Product

# Register your models here.
class OrderItemInline(admin.TabularInline):
    model = OrderItem

class OrderAdmin(admin.ModelAdmin):
    inlines = [
        OrderItemInline
    ]

admin.site.register(Order, OrderAdmin)

from django.contrib.auth.admin import UserAdmin
from api.models import User, Product

admin.site.register(User, UserAdmin)
admin.site.register(Product)