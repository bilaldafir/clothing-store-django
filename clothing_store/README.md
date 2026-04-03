# FashionHub E-Commerce Store

A professional Django-based e-commerce platform with a beautiful, modern UI and complete shopping cart functionality.

## Features

✨ **Core Features:**
- Product catalog with categories
- Shopping cart system (session-based)
- Checkout process
- Order management
- Stock management
- Sales reporting
- Admin dashboard

🎨 **UI/UX:**
- Professional, modern design
- Responsive layout (mobile & desktop)
- Smooth animations and transitions
- Interactive product cards
- Clean checkout flow

## Setup Instructions

### Prerequisites
- Python 3.14.3+
- pip (Python package manager)

### Installation

1. **Navigate to project directory:**
   ```bash
   cd "c:\Users\USER\Desktop\pfa project\clothing_store"
   ```

2. **Activate virtual environment:**
   ```bash
   # On Windows:
   ..\\.venv\\Scripts\\Activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django pillow
   ```

4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (admin account):**
   ```bash
   python manage.py createsuperuser
   ```
   - Username: admin
   - Email: admin@example.com
   - Password: admin123

6. **Run development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the store:**
   - **Store:** http://127.0.0.1:8000/
   - **Admin:** http://127.0.0.1:8000/admin/

## Project Structure

```
clothing_store/
├── manage.py                 # Django management script
├── db.sqlite3               # Database
├── clothing_store/          # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/                   # Main app
│   ├── models.py           # Database models (Product, Cart, CartItem, etc.)
│   ├── views.py            # View functions
│   ├── urls.py             # URL routing
│   ├── admin.py            # Admin configuration
│   ├── migrations/         # Database migrations
│   └── templates/store/    # HTML templates
├── static/store/           # CSS and static files
│   └── styles.css         # Professional styling
└── media/products/        # Product images
```

## Database Models

### Product
- Name, price, stock, description
- Category (ForeignKey)
- Image upload
- Size variants

### Cart & CartItem
- Session-based shopping cart
- Per-user cart management
- Size and quantity per item

### Sale
- Records completed orders
- Links to client and product
- Total price calculation

### Client
- Customer information
- Contact details

## Using the Store

### Customer Flow:
1. **Browse Products** - http://127.0.0.1:8000/
2. **View Product Details** - Click on any product
3. **Add to Cart** - Select size, quantity, click "Add to Cart"
4. **View Cart** - Click cart icon or go to /cart/
5. **Checkout** - Enter billing info
6. **Order Confirmation** - See success page

### Admin Tasks:
1. **Login to Admin** - http://127.0.0.1:8000/admin/
2. **Add Categories** - Create product categories
3. **Add Products** - Add products with images, prices, stock
4. **View Orders** - See all sales/orders
5. **View Stock** - Check product inventory

## URLs Reference

| URL | Purpose |
|-----|---------|
| `/` | Home page with featured products |
| `/products/` | Product catalog |
| `/product/<id>/` | Product detail page |
| `/cart/` | Shopping cart |
| `/add-to-cart/<id>/` | Add product to cart (POST) |
| `/checkout/` | Checkout page |
| `/stocks/` | Stock management view |
| `/reports/` | Sales reports |
| `/admin/` | Django admin panel |

## Key Technologies

- **Django 6.0.3** - Web framework
- **SQLite** - Database
- **HTML5 & CSS3** - Frontend
- **Python 3.14.3** - Backend

## Admin Credentials

```
Username: admin
Email: admin@example.com
Password: admin123
```

## Features Walkthrough

### 1. Shopping Cart
- Session-based (no login required)
- Add/remove items
- Adjust quantities
- Dynamic cart count in navbar

### 2. Responsive Design
- Works on all screen sizes
- Mobile-friendly layout
- Touch-friendly buttons

### 3. Professional Styling
- Modern gradient backgrounds
- Smooth animations
- Hover effects
- Professional color scheme (#1a1a1a, #ff6b35, #f7931e)

### 4. Product Management
- Upload product images
- Manage stock levels
- Track sales
- View top sellers

## Troubleshooting

### Server won't start
```bash
# Kill any existing process on port 8000
# Then try:
python manage.py runserver 0.0.0.0:8000
```

### Database errors
```bash
# Reset database:
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Missing migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

## Adding Sample Data

1. Go to Admin: http://127.0.0.1:8000/admin/
2. Login with admin credentials
3. Add Categories:
   - Shirts
   - Pants
   - Shoes
   - Accessories
4. Add Products под each category
5. Upload product images
6. Set prices and stock levels

## Performance Notes

- SQLite is suitable for development/demo
- For production, use PostgreSQL or MySQL
- Static files are served in development mode
- Images stored in `/media/products/`

## License

This is a demonstration project for educational purposes.

---

**Last Updated:** April 3, 2026
**Version:** 1.0 (Cart Edition)
