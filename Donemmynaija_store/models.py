"""
Database Models: Products, Orders, and Order Items
Developed by Donemmynaija Software Development / Emmanuel Kolawole Adeyemi
"""
from django.db import models
from django.contrib.auth.models import User


class Donemmynaija_Product(models.Model):
    """Stores product details displayed on the storefront."""
    Donemmynaija_name = models.CharField(max_length=200)
    Donemmynaija_description = models.TextField()
    Donemmynaija_price = models.DecimalField(max_digits=10, decimal_places=2)
    Donemmynaija_category = models.CharField(max_length=100, default='General')
    Donemmynaija_stock = models.PositiveIntegerField(default=15)
    Donemmynaija_image_url = models.URLField(
        max_length=500,
        default='https://placehold.co/600x400/111827/f59e0b?text=Donemmynaija+Store'
    )
    Donemmynaija_created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Donemmynaija_name


class Donemmynaija_Order(models.Model):
    """Stores placed customer orders linked to a registered user."""
    Donemmynaija_STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
    ]

    Donemmynaija_user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='Donemmynaija_orders'
    )
    Donemmynaija_total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    Donemmynaija_shipping_address = models.TextField()
    Donemmynaija_phone = models.CharField(max_length=30)
    Donemmynaija_status = models.CharField(
        max_length=20,
        choices=Donemmynaija_STATUS_CHOICES,
        default='Processing'
    )
    Donemmynaija_created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.Donemmynaija_user.username}"


class Donemmynaija_OrderItem(models.Model):
    """Stores individual line items inside an order."""
    Donemmynaija_order = models.ForeignKey(
        Donemmynaija_Order,
        on_delete=models.CASCADE,
        related_name='Donemmynaija_items'
    )
    Donemmynaija_product = models.ForeignKey(Donemmynaija_Product, on_delete=models.CASCADE)
    Donemmynaija_quantity = models.PositiveIntegerField(default=1)
    Donemmynaija_price = models.DecimalField(max_digits=10, decimal_places=2)

    def Donemmynaija_subtotal(self):
        """Calculate line item subtotal."""
        return self.Donemmynaija_price * self.Donemmynaija_quantity

    def __str__(self):
        return f"{self.Donemmynaija_quantity} x {self.Donemmynaija_product.Donemmynaija_name}"