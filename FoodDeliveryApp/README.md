# 🍴 Swiggy Clone — Django Food Delivery App

## Features
- **Browse food** items with images, veg/non-veg indicators, and prices
- **Category filtering** (Breakfast, South Indian, Beverages, etc.)
- **Search** for food items and restaurants
- **Restaurant pages** with full menu
- **Cart** with quantity controls and bill summary
- **Delivery addresses** — save Home/Work/Other addresses
- **Razorpay checkout** with INR payments
- **Order history** with payment status
- **Order tracking** — live status: Placed → Confirmed → Preparing → Out for Delivery → Delivered
- **User authentication** — Register, Login, Logout

## Setup Instructions

### 1. Install dependencies
```bash
pip install django mysqlclient razorpay pillow
```

### 2. Create MySQL database
```sql
CREATE DATABASE foodDb;
```

### 3. Run migrations
```bash
cd FoodDeliveryApp
python manage.py makemigrations food
python manage.py makemigrations
python manage.py migrate
```

### 4. Create superuser
```bash
python manage.py createsuperuser
```

### 5. Run the server
```bash
python manage.py runserver
```

### 6. Add data via Admin panel
Go to `http://127.0.0.1:8000/admin/` and add:
1. **Categories** (e.g., Breakfast, South Indian, Beverages, Snacks)
2. **Restaurants** (name, address, rating)
3. **Food Items** (link to restaurant + category, upload images from `food/static/food/images/`)

## Project Structure
```
FoodDeliveryApp/
├── manage.py
├── FoodDeliveryApp/          # Project config
│   ├── settings.py           # MySQL + Razorpay config
│   ├── urls.py
│   └── wsgi.py
├── food/                     # Core app
│   ├── models.py             # Category, Restaurant, FoodItem, Cart, Order, Review, DeliveryAddress
│   ├── views.py              # All views: home, search, cart, checkout, tracking
│   ├── urls.py               # 16 URL patterns
│   ├── admin.py              # All models registered
│   ├── templates/            # 9 templates
│   │   ├── home.html
│   │   ├── search_results.html
│   │   ├── category_food.html
│   │   ├── food_restaurants.html
│   │   ├── restaurant_menu.html
│   │   ├── cart.html
│   │   ├── checkout.html
│   │   ├── order_history.html
│   │   ├── order_tracking.html
│   │   └── manage_addresses.html
│   └── static/food/images/   # 20 food item images
├── Auth/                     # Authentication app
│   ├── views.py
│   ├── urls.py
│   └── templates/Auth/
│       ├── login.html
│       └── register.html
├── templates/
│   └── base.html             # Navbar + layout
└── media/food_images/        # Uploaded food images
```

## Razorpay (Test Mode)
The app uses Razorpay test keys. For production, replace the keys in `settings.py`.
