from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart_view, name='cart_view'),
    path('add-to-cart/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('update-cart/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('stocks/', views.stock_list, name='stock_list'),
    path('reports/', views.sales_report, name='sales_report'),
    path('api/payment-intent/', views.create_payment_intent, name='payment_intent'),
    path('api/whatsapp-order/', views.whatsapp_order, name='whatsapp_order'),
]
