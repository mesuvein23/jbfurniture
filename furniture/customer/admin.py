from django.contrib import admin
from . models import *


class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'product_price', 'quantity') 
    # prepopulated_fields = {'slug': ('blog_title',)}

class OrderAdmin(admin.ModelAdmin):
    list_display = ('fname', 'fname', 'email', 'phone','address','city','state','total_price') 
    # prepopulated_fields = {'slug': ('blog_title',)}

class CartItemAdmin(admin.ModelAdmin):
    list_display = ('product','cart','quantity','is_active')

class CartAdmin(admin.ModelAdmin):
    list_display = ('cart_id','date_added')

admin.site.register(Cart,CartAdmin)
admin.site.register(CartItem,CartItemAdmin)
admin.site.register(Order,OrderAdmin)
admin.site.register(OrderItem,OrderItemAdmin)
admin.site.register(Payment)
admin.site.register(Services)


