from django.contrib import admin
from vendor.models import *
# Register your models here.


# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('category_name',)}
    list_display = ('category_name', 'slug')
    
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'price', 'stock', 'category', 'modified_date', 'is_available') 
    prepopulated_fields = {'slug': ('product_name',)}

class InteriorAdmin(admin.ModelAdmin):
    list_display = ('interior_title', 'slug', 'interior_images', 'interior_description') 
    prepopulated_fields = {'slug': ('interior_title',)}

admin.site.register(Category,CategoryAdmin)
admin.site.register(Product,ProductAdmin)
admin.site.register(Interior,InteriorAdmin)
