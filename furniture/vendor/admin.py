from django.contrib import admin
from vendor.models import *
# Register your models here.

admin.site.site_header = "JB Furniture Admin"
admin.site.site_title = "JB Furniture Dashboard"
admin.site.index_title = "JB Furniture"


# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('category_name',)}
    list_display = ('category_name', 'slug')
    
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'price', 'stock', 'category', 'modified_date', 'is_available') 
    prepopulated_fields = {'slug': ('product_name',)}

class BlogAdmin(admin.ModelAdmin):
    list_display = ('blog_title', 'slug', 'blog_images', 'blog_description') 
    prepopulated_fields = {'slug': ('blog_title',)}

admin.site.register(Category,CategoryAdmin)
admin.site.register(Product,ProductAdmin)
admin.site.register(Blog,BlogAdmin)
