"""
Application Views: Storefront (index.html), Product Details, Cart, Orders & Auth
Developed by Donemmynaija Software Development / Emmanuel Kolawole Adeyemi
"""
from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Donemmynaija_Product, Donemmynaija_Order, Donemmynaija_OrderItem


def Donemmynaija_get_cart(request):
    """Retrieve session-based shopping cart dictionary."""
    return request.session.get('Donemmynaija_cart', {})


def Donemmynaija_seed_sample_products():
    """Auto-insert starter products on first visit so the storefront is populated."""
    if Donemmynaija_Product.objects.count() == 0:
        Donemmynaija_sample_items = [
            {
                'Donemmynaija_name': 'Donemmynaija Studio Headphones',
                'Donemmynaija_description': 'Closed-back monitor headphones engineered for clear basslines, studio mixing, and everyday listening.',
                'Donemmynaija_price': Decimal('79.99'),
                'Donemmynaija_category': 'Audio',
                'Donemmynaija_stock': 20,
                'Donemmynaija_image_url': 'https://placehold.co/600x400/111827/f59e0b?text=Studio+Headphones',
            },
            {
                'Donemmynaija_name': 'Pro Mechanical Keyboard',
                'Donemmynaija_description': 'Tactile switches, durable keycaps, and clean layout designed for developers and creators.',
                'Donemmynaija_price': Decimal('119.00'),
                'Donemmynaija_category': 'Accessories',
                'Donemmynaija_stock': 15,
                'Donemmynaija_image_url': 'https://placehold.co/600x400/1f2937/ffffff?text=Mechanical+Keyboard',
            },
            {
                'Donemmynaija_name': 'Creator Streetwear Hoodie',
                'Donemmynaija_description': 'Heavyweight cotton blend hoodie with minimalist styling for all-day comfort.',
                'Donemmynaija_price': Decimal('54.50'),
                'Donemmynaija_category': 'Apparel',
                'Donemmynaija_stock': 25,
                'Donemmynaija_image_url': 'https://placehold.co/600x400/0f172a/38bdf8?text=Creator+Hoodie',
            },
            {
                'Donemmynaija_name': 'Portable USB-C Hub',
                'Donemmynaija_description': 'Multi-port adapter featuring HDMI, USB 3.0, SD card slots, and fast power pass-through.',
                'Donemmynaija_price': Decimal('39.99'),
                'Donemmynaija_category': 'Electronics',
                'Donemmynaija_stock': 30,
                'Donemmynaija_image_url': 'https://placehold.co/600x400/1e293b/a7f3d0?text=USB-C+Hub',
            },
        ]
        for Donemmynaija_item in Donemmynaija_sample_items:
            Donemmynaija_Product.objects.create(**Donemmynaija_item)


def Donemmynaija_home_view(request):
    """Render index.html with product listings and optional search filter."""
    Donemmynaija_seed_sample_products()

    Donemmynaija_query = request.GET.get('q', '').strip()
    if Donemmynaija_query:
        Donemmynaija_products = Donemmynaija_Product.objects.filter(
            Donemmynaija_name__icontains=Donemmynaija_query
        )
    else:
        Donemmynaija_products = Donemmynaija_Product.objects.all().order_by('id')

    Donemmynaija_cart = Donemmynaija_get_cart(request)
    Donemmynaija_context = {
        'Donemmynaija_products': Donemmynaija_products,
        'Donemmynaija_query': Donemmynaija_query,
        'Donemmynaija_cart_count': sum(Donemmynaija_cart.values()),
    }
    return render(request, 'Donemmynaija_store/index.html', Donemmynaija_context)


def Donemmynaija_product_detail_view(request, product_id):
    """Render single product details page."""
    Donemmynaija_product = get_object_or_404(Donemmynaija_Product, id=product_id)
    Donemmynaija_cart = Donemmynaija_get_cart(request)

    Donemmynaija_context = {
        'Donemmynaija_product': Donemmynaija_product,
        'Donemmynaija_cart_count': sum(Donemmynaija_cart.values()),
    }
    return render(request, 'Donemmynaija_store/Donemmynaija_product_detail.html', Donemmynaija_context)


def Donemmynaija_add_to_cart_view(request, product_id):
    """Add product quantity to cart (supports standard form POST and JS fetch)."""
    Donemmynaija_product = get_object_or_404(Donemmynaija_Product, id=product_id)
    Donemmynaija_cart = Donemmynaija_get_cart(request)

    Donemmynaija_qty = max(1, int(request.POST.get('Donemmynaija_quantity', 1)))
    Donemmynaija_key = str(product_id)

    Donemmynaija_cart[Donemmynaija_key] = Donemmynaija_cart.get(Donemmynaija_key, 0) + Donemmynaija_qty
    request.session['Donemmynaija_cart'] = Donemmynaija_cart
    request.session.modified = True

    Donemmynaija_msg = f"Added {Donemmynaija_qty} x {Donemmynaija_product.Donemmynaija_name} to your cart."
    messages.success(request, Donemmynaija_msg)

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'Donemmynaija_status': 'success',
            'Donemmynaija_cart_count': sum(Donemmynaija_cart.values()),
            'Donemmynaija_message': Donemmynaija_msg,
        })

    return redirect('Donemmynaija_cart')


def Donemmynaija_update_cart_view(request, product_id):
    """Update item quantity in shopping cart."""
    if request.method == 'POST':
        Donemmynaija_cart = Donemmynaija_get_cart(request)
        Donemmynaija_key = str(product_id)
        Donemmynaija_new_qty = int(request.POST.get('Donemmynaija_quantity', 1))

        if Donemmynaija_new_qty > 0:
            Donemmynaija_cart[Donemmynaija_key] = Donemmynaija_new_qty
        elif Donemmynaija_key in Donemmynaija_cart:
            del Donemmynaija_cart[Donemmynaija_key]

        request.session['Donemmynaija_cart'] = Donemmynaija_cart
        request.session.modified = True
        messages.success(request, "Shopping cart updated.")

    return redirect('Donemmynaija_cart')


def Donemmynaija_remove_from_cart_view(request, product_id):
    """Remove item completely from shopping cart."""
    Donemmynaija_cart = Donemmynaija_get_cart(request)
    Donemmynaija_key = str(product_id)

    if Donemmynaija_key in Donemmynaija_cart:
        del Donemmynaija_cart[Donemmynaija_key]
        request.session['Donemmynaija_cart'] = Donemmynaija_cart
        request.session.modified = True
        messages.info(request, "Product removed from cart.")

    return redirect('Donemmynaija_cart')


def Donemmynaija_cart_view(request):
    """Display shopping cart items, calculated totals, and checkout form."""
    Donemmynaija_cart = Donemmynaija_get_cart(request)
    Donemmynaija_cart_items = []
    Donemmynaija_total = Decimal('0.00')

    for Donemmynaija_prod_id, Donemmynaija_qty in Donemmynaija_cart.items():
        Donemmynaija_product = get_object_or_404(Donemmynaija_Product, id=int(Donemmynaija_prod_id))
        Donemmynaija_subtotal = Donemmynaija_product.Donemmynaija_price * Donemmynaija_qty
        Donemmynaija_total += Donemmynaija_subtotal

        Donemmynaija_cart_items.append({
            'Donemmynaija_product': Donemmynaija_product,
            'Donemmynaija_quantity': Donemmynaija_qty,
            'Donemmynaija_subtotal': Donemmynaija_subtotal,
        })

    Donemmynaija_context = {
        'Donemmynaija_cart_items': Donemmynaija_cart_items,
        'Donemmynaija_total': Donemmynaija_total,
        'Donemmynaija_cart_count': sum(Donemmynaija_cart.values()),
    }
    return render(request, 'Donemmynaija_store/Donemmynaija_cart.html', Donemmynaija_context)


@login_required
def Donemmynaija_checkout_view(request):
    """Create Order and OrderItems in database, reduce stock, and clear cart."""
    if request.method == 'POST':
        Donemmynaija_cart = Donemmynaija_get_cart(request)
        if not Donemmynaija_cart:
            messages.error(request, "Your cart is empty.")
            return redirect('Donemmynaija_home')

        Donemmynaija_address = request.POST.get('Donemmynaija_shipping_address', '').strip()
        Donemmynaija_phone = request.POST.get('Donemmynaija_phone', '').strip()

        if not Donemmynaija_address or not Donemmynaija_phone:
            messages.error(request, "Please enter both shipping address and phone number.")
            return redirect('Donemmynaija_cart')

        Donemmynaija_order = Donemmynaija_Order.objects.create(
            Donemmynaija_user=request.user,
            Donemmynaija_shipping_address=Donemmynaija_address,
            Donemmynaija_phone=Donemmynaija_phone,
            Donemmynaija_total_amount=Decimal('0.00'),
            Donemmynaija_status='Processing',
        )

        Donemmynaija_grand_total = Decimal('0.00')

        for Donemmynaija_prod_id, Donemmynaija_qty in Donemmynaija_cart.items():
            Donemmynaija_product = get_object_or_404(Donemmynaija_Product, id=int(Donemmynaija_prod_id))
            Donemmynaija_unit_price = Donemmynaija_product.Donemmynaija_price

            Donemmynaija_OrderItem.objects.create(
                Donemmynaija_order=Donemmynaija_order,
                Donemmynaija_product=Donemmynaija_product,
                Donemmynaija_quantity=Donemmynaija_qty,
                Donemmynaija_price=Donemmynaija_unit_price,
            )

            if Donemmynaija_product.Donemmynaija_stock >= Donemmynaija_qty:
                Donemmynaija_product.Donemmynaija_stock -= Donemmynaija_qty
                Donemmynaija_product.save()

            Donemmynaija_grand_total += Donemmynaija_unit_price * Donemmynaija_qty

        Donemmynaija_order.Donemmynaija_total_amount = Donemmynaija_grand_total
        Donemmynaija_order.save()

        request.session['Donemmynaija_cart'] = {}
        request.session.modified = True

        messages.success(request, f"Order #{Donemmynaija_order.id} placed successfully!")
        return redirect('Donemmynaija_orders')

    return redirect('Donemmynaija_cart')


@login_required
def Donemmynaija_orders_view(request):
    """Display order history for the logged-in user."""
    Donemmynaija_orders = Donemmynaija_Order.objects.filter(
        Donemmynaija_user=request.user
    ).order_by('-Donemmynaija_created_at')

    Donemmynaija_cart = Donemmynaija_get_cart(request)
    Donemmynaija_context = {
        'Donemmynaija_orders': Donemmynaija_orders,
        'Donemmynaija_cart_count': sum(Donemmynaija_cart.values()),
    }
    return render(request, 'Donemmynaija_store/Donemmynaija_orders.html', Donemmynaija_context)


def Donemmynaija_register_view(request):
    """Handle new user registration."""
    if request.method == 'POST':
        Donemmynaija_username = request.POST.get('Donemmynaija_username', '').strip()
        Donemmynaija_email = request.POST.get('Donemmynaija_email', '').strip()
        Donemmynaija_password = request.POST.get('Donemmynaija_password', '')

        if not Donemmynaija_username or not Donemmynaija_password:
            messages.error(request, "Username and password are required.")
            return redirect('Donemmynaija_register')

        if User.objects.filter(username=Donemmynaija_username).exists():
            messages.error(request, "Username already taken. Please try another.")
            return redirect('Donemmynaija_register')

        Donemmynaija_user = User.objects.create_user(
            username=Donemmynaija_username,
            email=Donemmynaija_email,
            password=Donemmynaija_password,
        )
        login(request, Donemmynaija_user)
        messages.success(request, f"Account created! Welcome, {Donemmynaija_user.username}.")
        return redirect('Donemmynaija_home')

    return render(request, 'Donemmynaija_store/Donemmynaija_register.html')


def Donemmynaija_login_view(request):
    """Authenticate and sign in an existing user."""
    if request.method == 'POST':
        Donemmynaija_username = request.POST.get('Donemmynaija_username', '').strip()
        Donemmynaija_password = request.POST.get('Donemmynaija_password', '')

        Donemmynaija_user = authenticate(
            request,
            username=Donemmynaija_username,
            password=Donemmynaija_password,
        )

        if Donemmynaija_user is not None:
            login(request, Donemmynaija_user)
            messages.success(request, f"Welcome back, {Donemmynaija_user.username}!")
            Donemmynaija_next = request.GET.get('next')
            return redirect(Donemmynaija_next if Donemmynaija_next else 'Donemmynaija_home')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'Donemmynaija_store/Donemmynaija_login.html')


def Donemmynaija_logout_view(request):
    """Log out the current user."""
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('Donemmynaija_home')