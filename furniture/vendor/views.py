from django.shortcuts import render,redirect
from django.views.generic import TemplateView,ListView,UpdateView,DetailView,CreateView,DeleteView
from . models import *
from django.contrib import messages
from django.http import JsonResponse,HttpResponse
from django.contrib.auth import authenticate,login,logout
import json
from vendor.models import *
import datetime
from django.conf import settings
from django.core.mail import send_mail
from django.urls import reverse_lazy
from tinymce.models import HTMLField
import re
# Create your views here.


class home(TemplateView):
    template_name = 'vendor/home.html'

def vendor(request):
    return render(request, 'vendor/admin/index.html') 

def register(request):
    return render(request, 'vendor/auth/register.html')

def is_valid_password(password):
            # Password criteria: Minimum length 8, at least one uppercase, one lowercase, one digit
        if re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[a-zA-Z\d]{8,}$", password):
            return True
        else:
            return False

def HandleRegister(request):
    if request.method == "POST":
        # firstname = request.POST['fname']
        # lastname = request.POST['lname']
        username = request.POST['username']
        email = request.POST['email']
        pass1 = request.POST['password1']
        pass2 =request.POST['password2']


        user= User.objects.create_user(username, email, pass1)
        return redirect('home')
            
            # if pass1!=pass2:
            #         messages.error(request, "Password does not match!!")
            #         return redirect('home')
            # elif not is_valid_password(pass1):
            #     messages.error(request, "Fill the criteria")
            # elif not username.isalnum():
            #     messages.error(request,"Username must be alphanumeric")
            # elif len(username)<3:
            #     messages.error(request,"username should be greater than 3 characters")    
            # else:
            #     user= User.objects.create_user(fname, lname, username, email, pass1, pass2, zip, phone)
            #     subject = 'Order Placed Successfully'
            #     message = f'Hi {user.username}, Thank you for registering in Jayabarahifurniture.'
            #     email_from = settings.EMAIL_HOST_USER
            #     recipient_list = [user.email, ]
            #     send_mail( subject, message, email_from, recipient_list )
            #     messages.success(request, "User registered successfully")
            #     return redirect('home')
            
        # except Exception as e:
        #     messages.error(request, f"An unexpected error occurred: {e}")
        #     return redirect('home')

    return render(request, 'vendor/vendorregister.html')

class Login(TemplateView):
    template_name = 'vendor/auth/login.html'

def HandleLogin(request):
    if request.method == "POST":
        login_user =request.POST['loginuser']
        login_password = request.POST['login_password']

        user =authenticate(request,username=login_user,password=login_password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successfully")   
            return redirect('vendor')
        else:
            messages.error(request, "Invalid Username or Password")   
            
    
   
def HandleLogout(request):
    logout(request)
    messages.success(request, "Logout Successfully")
    return redirect('vlogin')


def add_category(request):
    if request.method == 'POST':
        # Access form fields
        name = request.POST['category_name']
        slug = request.POST['slug']
        description = request.POST['description']
        category_image = request.FILES.get('category_image', None)  # Use request.FILES for file uploads

        # Print statements for debugging
        print(name)
        print(slug)
        print(description)
        print(category_image)

        # Create the Category instance
        try:
            allpost = Category.objects.create(
                category_name=name,
                slug=slug,
                description=description,
                category_image=category_image
            )
            # Optionally redirect to a success page or back to the form
            return HttpResponse("Category added successfully!")
        
        except Exception as e:
            # Handle any unexpected errors
            return HttpResponse(f"An error occurred: {e}")

    return render(request, 'vendor/category/addcategory.html')

class CategoryListView(ListView):
    model = Category
    template_name = 'vendor/category/show_categories.html'

class CategoryUpdateView(UpdateView):
    model = Category
    fields = '__all__'
    template_name= "vendor/category/categories_edit.html"    
    success_url = reverse_lazy ('categories_list')

class CategoryDeleteView(DeleteView):
    model = Category
    success_url = reverse_lazy('categories_list')  # Redirect after successful deletion
    template_name = 'vendor/delete.html'  # Template for confirmation

def add_products(request):
    if request.method == 'POST':
        p_name = request.POST['product_name']
        p_slug = request.POST['productslug']
        p_description = request.POST['description']
        p_specification = request.POST['specification']
        p_price = request.POST['price']
        p_images = request.FILES.get('images')
        p_stock = request.POST['stock']
        p_available = request.POST['is_available']
        p_category_id = request.POST['category']

        try:

            p_category = Category.objects.get(id=p_category_id)
            
            allproduct = Product.objects.create(
                product_name = p_name,
                slug=p_slug,
                description=p_description,
                specification=p_specification,
                price=p_price,
                images=p_images,
                stock=p_stock,
                is_available=p_available,
                category=p_category,
            )

            # Optionally redirect to a success page or back to the form
            return HttpResponse("Product added successfully!")
        
        except Exception as e:
            # Handle any unexpected errors
            return HttpResponse(f"An error occurred: {e}")

    categories = Category.objects.all()   
    return render(request, 'vendor/products/addproduct.html', {'categories': categories})


class ProductListView(ListView):
    model = Product
    template_name = 'vendor/products/show_product.html'

class ProductDeleteView(DeleteView):
    model = Product
    success_url = reverse_lazy('productShow')  # Redirect after successful deletion
    template_name = 'vendor/delete.html'  # Template for confirmation


def addinterio(request):
    if request.method == 'POST':
        title = request.POST['interior_title']
        slug = request.POST['slug']
        description = request.POST['description']
        images = request.FILES.get('interior_images')


        try:
            allinterior = Interior.objects.create(
                interior_title = title,
                slug=slug,
                interior_description=description,
                interior_images=images,
            )

            # Optionally redirect to a success page or back to the form
            return HttpResponse("Interior 3D added successfully!")
            
        except Exception as e:
            # Handle any unexpected errors
            return HttpResponse(f"An error occurred: {e}")

    return render(request, 'vendor/interiors/addInterior.html')
    


