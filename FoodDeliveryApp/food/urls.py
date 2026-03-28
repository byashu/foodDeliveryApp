from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search_view, name='search'),
    path('category/<int:category_id>/', views.category_food, name='category_food'),
    path('food/<int:food_id>/', views.food_restaurants, name='food_restaurants'),
    path('restaurant/<int:restaurant_id>/', views.restaurant_menu, name='restaurant_menu'),
    path('add-to-cart/<int:food_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/increase/<int:item_id>/', views.increase_quantity, name='increase_quantity'),
    path('cart/decrease/<int:item_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('cart/remove/<int:item_id>/', views.remove_cart_item, name='remove_cart_item'),
    path('addresses/', views.manage_addresses, name='manage_addresses'),
    path('addresses/delete/<int:address_id>/', views.delete_address, name='delete_address'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.order_history, name='order_history'),
    path('orders/track/<int:order_id>/', views.order_tracking, name='order_tracking'),
    path('payment-success/', views.payment_success, name='payment_success'),
]
