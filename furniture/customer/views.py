from django.shortcuts import render,redirect
from . models import *
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.core.exceptions import ObjectDoesNotExist
import datetime
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.core.paginator import Paginator

# Create your views here.
def home(request):
    sale_products = Product.objects.filter(is_available=True)
    all_interio =  Blog.objects.all()
    return render(request, 'customer/main/home.html', {'sale_products':sale_products,'all_interio':all_interio})

def sale_products(request):
    sale_products = Product.objects.filter(is_available=True)
    return render(request, 'customer/products/allsale_products.html', {'sale_products':sale_products})

def contact(request):
    return render(request, 'customer/main/contact.html')

def aboutus(request):
    return render(request, 'customer/main/aboutus.html')

def reviews(request):
    return render(request, 'customer/products/review_page.html')

def blogs(request):
    all_interio =  Blog.objects.all()
    return render(request, 'customer/main/blogs/all_blogs.html', {'all_interio':all_interio})

def blogs_detail(request, slug):
    all_blog = Blog.objects.get(slug=slug)    
    return render(request, 'customer/main/blogs/blog.html', {'all_blog': all_blog})

    
def HandleSearchData(request):
    query=request.GET['query']
    if not query:
        search_data=Product.objects.none()
        messages.warning(request, "Enter the  proper search query")
        return render(request,'customer/search.html',{'search':search_data})
    
    elif len(query)>72:
        messages.warning(request,"the search query doesnot exits")
        return render(request,'search.html')
       
    else:
        title=Product.objects.filter(product_name__icontains=query)
        description=Product.objects.filter(description__icontains=query)
        search_data=title.union(description)
        return render(request,'customer/main/search.html',{'search':search_data})
    

def services(request):
    services = Services.objects.all()
    return render(request, 'main/ourservices.html') 

def products(request, category_slug=None):
    categories = None
    products = None
    
    
    if category_slug != None:
        categories = get_object_or_404(Category, slug=category_slug)
        products = Product.objects.filter(category = categories, is_available=True)
        product_count = products.count()
        paginator = Paginator (products,9)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        total_pages = paginator.num_pages
        

    else:
        products = Product.objects.all().filter(is_available=True)
        product_count = products.count()
        print(products)
    
    

    return render(request, 'customer/products/product.html', { 'products' : products,'page_obj':page_obj, 'total_pages':total_pages, 'categories' : categories})

def categories(request):
    categories = Category.objects.all()
    return render(request, 'customer/categories/categories.html', {'categories' :categories})

def categories_display(request):
    categories = Category.objects.all()
    return render(request, 'customer/main/home.html', {'categories' :categories})

def show_categories_item(request,category_slug):
    categories = Category.objects.filter(slug = category_slug)
    return render(request, 'customer/categories/show_categories_item.html', {'categories': categories })

def products_detail(request, category_slug, product_slug):
    try:
        single_product = Product.objects.get(category__slug=category_slug, slug=product_slug)
        in_Cart = CartItem.objects.filter(cart__cart_id=_cart_id(request), product=single_product).exists()

    except Exception as e:
        raise e
    
    return render(request, 'customer/products/product_detail.html', {'single_product': single_product, 'in_Cart' : in_Cart })

def _cart_id(request):
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart 

def add_cart(request, product_id):
    product = Product.objects.get(id = product_id) #get the product

    try:
        cart = Cart.objects.get(cart_id=_cart_id(request)) #get the cart using the arid present in the seession 
    except Cart.DoesNotExist:
        cart = Cart.objects.create(
            cart_id = _cart_id(request)
        )
    cart.save()

    try:
        cart_item = CartItem.objects.get(product = product, cart= cart)
        cart_item.quantity+=1 #cart_item.quantity = cart_item.quantity+1
        cart_item.save()
    
    except CartItem.DoesNotExist:
        cart_item = CartItem.objects.create(
            product = product,
            quantity =1,
            cart =cart,
        )
        cart_item.save()
    messages.success(request, 'Product Added to Cart')
    return redirect('cart')


def cart(request, total =0, quantity=0, cart_items=None):
    try:
        cart = Cart.objects.get(cart_id = _cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, is_active = True)
        for cart_item in cart_items:
            total+= (cart_item.product.price * cart_item.quantity)
            print(total)
            quantity += cart_item.quantity
            print(quantity)
    except ObjectDoesNotExist:
        pass

    return render(request, 'customer/cart/cart.html', {'total':total, 'quantity':quantity, 'cart_items':cart_items})


def remove_cart(request, product_id):
    cart = Cart.objects.get(cart_id = _cart_id(request))
    product = get_object_or_404(Product, id = product_id)
    cart_item = CartItem.objects.get(product = product, cart= cart)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()

    else: 
        cart_item.delete()
    return redirect('cart')


def remove_cart_items(request, product_id):
    cart = Cart.objects.get(cart_id = _cart_id(request))
    product = get_object_or_404(Product, id =product_id)
    cart_item = CartItem.objects.get(product = product, cart= cart)
    cart_item.delete()
    messages.warning(request, 'Product remove from Cart')
    return redirect('cart')

def checkout(request, total =0, quantity=0, cart_items=None):
    try:
        cart = Cart.objects.get(cart_id = _cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, is_active = True)

        for cart_item in cart_items:
            total+= (cart_item.product.price * cart_item.quantity)
            print(total)
            quantity += cart_item.quantity
    except ObjectDoesNotExist:
        pass

    return render(request, 'customer/cart/checkout.html', {'total':total, 'quantity':quantity, 'cart_items':cart_items})

def buynow(request):
    return render(request, 'customer/order/buynow.html')

def placeorder(request,  total =0, quantity=0, cart_items=None):
    try:
        cart = Cart.objects.get(cart_id = _cart_id(request))
    except Cart.DoesNotExist:
        return redirect('/')
    
    cart_items = CartItem.objects.filter(cart=cart, is_active = True)

    for cart_item in cart_items:
        total+= (cart_item.product.price * cart_item.quantity)
        print(total)
        quantity += cart_item.quantity
    
    if request.method == 'POST':
        # saveorder
        neworder = Order()
        neworder.fname = request.POST.get('fname')
        neworder.lname = request.POST.get('lname')
        neworder.email = request.POST.get('email')
        neworder.phone = request.POST.get('phone')
        neworder.address = request.POST.get('address')
        neworder.city = request.POST.get('city')
        neworder.state = request.POST.get('state')
        neworder.country = request.POST.get('country')
        neworder.zipcode = request.POST.get('zipcode')
        neworder.payment_mode = request.POST.get('payment_mode')
        neworder.total_price = total
        neworder.save()


        # generate invoice order or tracking number
        # yr = int(datetime.date.today().strftime('%Y'))
        # dt = int(datetime.date.today().strftime('%d'))
        # mt = int(datetime.date.today().strftime('%m'))
        d = datetime.date.today()
        current_date = d.strftime("%Y%d%m")
        order_number = current_date +str(neworder.id)
        neworder.tracking_no = order_number
        neworder.save()

        # create orderitem entries
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=neworder,
                product=cart_item.product,
                quantity=cart_item.quantity,
                product_price=cart_item.product.price
            )
        
        #sending email using all ordered products
        product_list = ", ".join([item.product.product_name for item in cart_items])
        subject = 'JB Furniture - New Order Received'
        message = f'Hi, you received a new order containing: {product_list}.'
        email_from = settings.EMAIL_HOST_USER
        recipient_list = ['jayabarahifurniture@gmail.com']
        send_mail( subject, message, email_from, recipient_list )
    
        cart_items.delete()
    
        return redirect('/home/')
    else:   
        return redirect('/')

