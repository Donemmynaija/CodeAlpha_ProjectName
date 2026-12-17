"""
Root URL Configuration
Developed by Donemmynaija Software Development / Emmanuel Kolawole Adeyemi
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Donemmynaija_store.urls')),
]