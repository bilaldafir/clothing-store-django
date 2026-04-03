from django.contrib import admin
from .models import Client, Category, Product, Sale, Cart, CartItem

class ClientAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at']

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']

class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['name']

class SaleAdmin(admin.ModelAdmin):
    list_display = ['product', 'client', 'quantity', 'total_price', 'date']
    list_filter = ['date']

class CartAdmin(admin.ModelAdmin):
    list_display = ['session_key', 'created_at', 'updated_at']

class CartItemAdmin(admin.ModelAdmin):
    list_display = ['cart', 'product', 'quantity', 'size']

# Register models
admin.site.register(Client, ClientAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Sale, SaleAdmin)
admin.site.register(Cart, CartAdmin)
admin.site.register(CartItem, CartItemAdmin)

