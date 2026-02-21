from django.urls import path
from . views import *
from . import views

urlpatterns = [
	#Leave as empty string for base url
	path('', views.home, name="home"),
	# path('navbar/', views.navbar, name="navbar"),
	path('contact/', views.contact, name="contact"),
	path('aboutus/', views.aboutus, name="aboutus"),
	path('services/',views.services, name="services"),
    

	path('products/', views.products, name="products"),
	path('products/<slug:category_slug>/', views.products, name="products_by_category"),
	path('products/<slug:category_slug>/<slug:product_slug>', views.products_detail, name="products_detail"),
	path('sale/', views.sale_products, name="sale"),
	# path('availableproducts/', views.sale_products, name="sale"),
    
	path('categories/', views.categories, name="categories"),
	path('categories/<slug:category_slug>/', views.show_categories_item, name="category_item"),	
    
	path('add_cart/<int:product_id>/', views.add_cart, name="add_cart"),
	path('remove_cart/<int:product_id>/', views.remove_cart, name="remove_cart"),
	path('remove_cart_items/<int:product_id>/', views.remove_cart_items, name="remove_cart_items"),
    
    
	path('checkout/', views.checkout, name="checkout"),
	path('placeorder/', views.placeorder, name="placeorder"),
	path('buynow/', views.buynow, name="buynow"),
    
	path('cart/', views.cart, name="cart"),
    
	path('search/', views.HandleSearchData, name="search"),
    path('review/',views.reviews,name="reviews"),
    path('blogs/',views.blogs,name="blogs"),
    path('blog/<slug:slug>/', views.blogs_detail, name='blog_detail'),
    
]