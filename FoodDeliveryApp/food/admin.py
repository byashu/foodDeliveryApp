from django.contrib import admin
from .models import (
    Category, Restaurant, FoodItem, Cart, CartItem,
    DeliveryAddress, Order, OrderItem, Review
)

admin.site.register(Category)
admin.site.register(Restaurant)
admin.site.register(FoodItem)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(DeliveryAddress)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Review)
