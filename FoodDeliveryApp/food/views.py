from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
import razorpay
from django.conf import settings
from .models import (
    Category, Cart, CartItem, FoodItem, Restaurant,
    Order, OrderItem, DeliveryAddress
)


# ──────────────────────────────────────────────
# Home  (UPDATED — now passes categories too)
# ──────────────────────────────────────────────
def home(request):
    foods = FoodItem.objects.all()
    categories = Category.objects.all()
    return render(request, 'home.html', {
        'foods': foods,
        'categories': categories,
    })


# ──────────────────────────────────────────────
# Search  (NEW)
# ──────────────────────────────────────────────
def search_view(request):
    query = request.GET.get('q', '')
    foods = FoodItem.objects.none()
    restaurants = Restaurant.objects.none()

    if query:
        foods = FoodItem.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
        restaurants = Restaurant.objects.filter(
            Q(name__icontains=query) | Q(address__icontains=query)
        )

    return render(request, 'search_results.html', {
        'query': query,
        'foods': foods,
        'restaurants': restaurants,
    })


# ──────────────────────────────────────────────
# Category filter  (NEW)
# ──────────────────────────────────────────────
def category_food(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    foods = FoodItem.objects.filter(category=category)
    return render(request, 'category_food.html', {
        'category': category,
        'foods': foods,
    })


# ──────────────────────────────────────────────
# Food → Restaurants  (EXISTING — unchanged)
# ──────────────────────────────────────────────
def food_restaurants(request, food_id):
    food = get_object_or_404(FoodItem, id=food_id)
    restaurants = Restaurant.objects.filter(fooditem__name=food.name)
    return render(request, 'food_restaurants.html', {
        'food': food,
        'restaurants': restaurants,
    })


# ──────────────────────────────────────────────
# Restaurant menu  (EXISTING — unchanged)
# ──────────────────────────────────────────────
def restaurant_menu(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    foods = FoodItem.objects.filter(restaurant=restaurant)
    return render(request, 'restaurant_menu.html', {
        'restaurant': restaurant,
        'foods': foods,
    })


# ──────────────────────────────────────────────
# Cart  (EXISTING — unchanged)
# ──────────────────────────────────────────────
@login_required(login_url='loginu')
def add_to_cart(request, food_id):
    food = get_object_or_404(FoodItem, id=food_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, food=food)
    cart_item.save()
    return redirect('cart')


@login_required(login_url='loginu')
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.all()
    total_price = sum(item.food.price * item.quantity for item in cart_items)
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price,
    })


def increase_quantity(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.quantity += 1
    cart_item.save()
    return redirect('cart')


def decrease_quantity(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart')


@login_required
def remove_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    return redirect('cart')


# ──────────────────────────────────────────────
# Delivery Address  (NEW)
# ──────────────────────────────────────────────
@login_required
def manage_addresses(request):
    addresses = DeliveryAddress.objects.filter(user=request.user)
    if request.method == 'POST':
        DeliveryAddress.objects.create(
            user=request.user,
            label=request.POST.get('label', 'Home'),
            full_address=request.POST.get('full_address'),
            city=request.POST.get('city'),
            pincode=request.POST.get('pincode'),
            phone=request.POST.get('phone'),
            is_default=not addresses.exists(),
        )
        return redirect('manage_addresses')

    return render(request, 'manage_addresses.html', {
        'addresses': addresses,
    })


@login_required
def delete_address(request, address_id):
    address = get_object_or_404(DeliveryAddress, id=address_id, user=request.user)
    address.delete()
    return redirect('manage_addresses')


# ──────────────────────────────────────────────
# Checkout  (UPDATED — uses delivery address)
# ──────────────────────────────────────────────
@login_required
def checkout(request):
    cart = Cart.objects.get(user=request.user)
    cart_items = cart.items.all()

    total_price = sum(item.food.price * item.quantity for item in cart_items)

    addresses = DeliveryAddress.objects.filter(user=request.user)
    default_address = addresses.filter(is_default=True).first() or addresses.first()

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    payment = client.order.create({
        "amount": int(total_price * 100),
        "currency": "INR",
        "payment_capture": "1"
    })

    order = Order.objects.create(
        user=request.user,
        total_price=total_price,
        razorpay_order_id=payment['id'],
        delivery_address=default_address,
    )

    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            food=item.food,
            quantity=item.quantity,
            price=item.food.price,
        )

    return render(request, 'checkout.html', {
        'order': order,
        'payment': payment,
        'cart_items': cart_items,
        'total_price': total_price,
        'razorpay_key': settings.RAZORPAY_KEY_ID,
        'addresses': addresses,
        'default_address': default_address,
    })


# ──────────────────────────────────────────────
# Order History  (EXISTING — unchanged)
# ──────────────────────────────────────────────
@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'order_history.html', {
        'orders': orders,
    })


# ──────────────────────────────────────────────
# Order Tracking  (NEW)
# ──────────────────────────────────────────────
@login_required
def order_tracking(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'order_tracking.html', {
        'order': order,
    })


# ──────────────────────────────────────────────
# Payment Success  (EXISTING — unchanged)
# ──────────────────────────────────────────────
@login_required
def payment_success(request):
    razorpay_payment_id = request.GET.get('payment_id')
    razorpay_order_id = request.GET.get('order_id')

    try:
        order = Order.objects.get(
            razorpay_order_id=razorpay_order_id,
            user=request.user
        )
        order.paid = True
        order.status = 'confirmed'
        order.save()

        cart = Cart.objects.get(user=request.user)
        cart.items.all().delete()
    except Exception:
        pass

    return redirect('order_history')
