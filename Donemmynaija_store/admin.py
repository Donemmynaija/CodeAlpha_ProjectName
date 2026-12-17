"""
Admin Panel Registration
Developed by Donemmynaija Software Development / Emmanuel Kolawole Adeyemi
"""
from django.contrib import admin
from .models import Donemmynaija_Product, Donemmynaija_Order, Donemmynaija_OrderItem

admin.site.register(Donemmynaija_Product)
admin.site.register(Donemmynaija_Order)
admin.site.register(Donemmynaija_OrderItem)