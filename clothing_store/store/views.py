from django.shortcuts import render, get_object_or_404, redirect
from django.db import models
from .models import Product, Sale, Category, Cart, CartItem
from django.http import JsonResponse
import stripe
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt

stripe.api_key = settings.STRIPE_SECRET_KEY

def stock_list(request):
    products = Product.objects.all().order_by('-stock')
    for product in products:
        product.price_mad = round(float(product.price) * 10.5, 2)
    top_sellers = Sale.objects.values('product__name').annotate(total_qty=models.Sum('quantity')).order_by('-total_qty')[:5]
    context = {'products': products, 'top_sellers': top_sellers}
    return render(request, 'store/stock_list.html', context)

def sales_report(request):
    from django.db.models import Sum
    total_sales = Sale.objects.aggregate(total=Sum('total_price'))['total'] or 0
    total_sales_mad = round(float(total_sales) * 10.5, 2)
    sales = Sale.objects.all().order_by('-date')[:20]
    for sale in sales:
        sale.total_price_mad = round(float(sale.total_price) * 10.5, 2)
    context = {'total_sales': total_sales, 'total_sales_mad': total_sales_mad, 'sales': sales}
    return render(request, 'store/sales_report.html', context)

def home(request):
    categories = Category.objects.all()
    featured_products = Product.objects.filter(stock__gt=0)[:6]
    for product in featured_products:
        product.price_mad = round(float(product.price) * 10.5, 2)
    cart_count = get_cart_count(request)
    context = {'categories': categories, 'featured_products': featured_products, 'cart_count': cart_count}
    return render(request, 'store/home.html', context)

def product_list(request):
    products = Product.objects.filter(stock__gt=0)
    for product in products:
        product.price_mad = round(float(product.price) * 10.5, 2)
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    categories = Category.objects.all()
    cart_count = get_cart_count(request)
    context = {'products': products, 'categories': categories, 'selected_category': category_id, 'cart_count': cart_count}
    return render(request, 'store/product_list.html', context)

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.price_mad = round(float(product.price) * 10.5, 2)
    cart_count = get_cart_count(request)
    context = {'product': product, 'cart_count': cart_count}
    return render(request, 'store/product_detail.html', context)

def get_or_create_cart(request):
    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key
    cart, created = Cart.objects.get_or_create(session_key=session_key)
    return cart

def get_cart_count(request):
    cart = get_or_create_cart(request)
    return cart.get_item_count()

def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = get_or_create_cart(request)
    
    size = request.POST.get('size', '')
    quantity = int(request.POST.get('quantity', 1))
    
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        size=size,
        defaults={'quantity': quantity}
    )
    
    if not created:
        cart_item.quantity += quantity
        cart_item.save()
    
    return redirect('cart_view')

def cart_view(request):
    cart = get_or_create_cart(request)
    for item in cart.items.all():
        item.price_mad = round(float(item.product.price) * 10.5, 2)
    context = {'cart': cart}
    return render(request, 'store/cart.html', context)

def update_cart_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity <= 0:
        item.delete()
    else:
        item.quantity = quantity
        item.save()
    
    return redirect('cart_view')

def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('cart_view')

def checkout(request):
    cart = get_or_create_cart(request)
    for item in cart.items.all():
        item.price_mad = round(float(item.product.price) * 10.5, 2)
    if request.method == 'POST':
        client_name = request.POST.get('client_name')
        client_email = request.POST.get('client_email')
        client_phone = request.POST.get('client_phone')
        
        # Create or get client
        from .models import Client
        client, _ = Client.objects.get_or_create(
            email=client_email,
            defaults={'name': client_name, 'phone': client_phone}
        )
        
        # Create sales records
        for item in cart.items.all():
            Sale.objects.create(
                client=client,
                product=item.product,
                quantity=item.quantity,
                total_price=item.get_subtotal()
            )
        
        # Clear cart
        cart.items.all().delete()
        
        return render(request, 'store/order_confirmation.html', {'client': client})
    
    context = {'cart': cart}
    return render(request, 'store/checkout.html', context)

@csrf_exempt
def create_payment_intent(request):
    if request.method == 'POST':
        cart = get_or_create_cart(request)
        amount = int(cart.get_total() * 100)  # Amount in cents
        try:
            intent = stripe.PaymentIntent.create(
                amount=amount,
                currency='mad',
            )
            return JsonResponse({'client_secret': intent.client_secret})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

def whatsapp_order(request):
    cart = get_or_create_cart(request)
    message = "Hello, I would like to place an order:\n"
    for item in cart.items.all():
        message += f"- {item.product.name} (Size: {item.size or 'N/A'}) x{item.quantity} = {item.get_subtotal_mad()} MAD\n"
    message += f"Total: {cart.get_total_mad()} MAD\nPlease confirm my order."
    whatsapp_url = f"https://wa.me/{settings.WHATSAPP_NUMBER}?text={message.replace(' ', '%20').replace('\n', '%0A')}"
    return JsonResponse({'whatsapp_url': whatsapp_url})



