"""
Store Application URL Routes
Developed by Donemmynaija Software Development / Emmanuel Kolawole Adeyemi
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.Donemmynaija_home_view, name='Donemmynaija_home'),
    path('product/<int:product_id>/', views.Donemmynaija_product_detail_view, name='Donemmynaija_product_detail'),
    path('cart/', views.Donemmynaija_cart_view, name='Donemmynaija_cart'),
    path('cart/add/<int:product_id>/', views.Donemmynaija_add_to_cart_view, name='Donemmynaija_add_to_cart'),
    path('cart/update/<int:product_id>/', views.Donemmynaija_update_cart_view, name='Donemmynaija_update_cart'),
    path('cart/remove/<int:product_id>/', views.Donemmynaija_remove_from_cart_view, name='Donemmynaija_remove_from_cart'),
    path('checkout/', views.Donemmynaija_checkout_view, name='Donemmynaija_checkout'),
    path('orders/', views.Donemmynaija_orders_view, name='Donemmynaija_orders'),
    path('register/', views.Donemmynaija_register_view, name='Donemmynaija_register'),
    path('login/', views.Donemmynaija_login_view, name='Donemmynaija_login'),
    path('logout/', views.Donemmynaija_logout_view, name='Donemmynaija_logout'),
]