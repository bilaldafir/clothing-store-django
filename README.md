# DAFIRDEROUI - Clothing Store Django Application

A modern, full-featured e-commerce platform for a clothing store built with Django, featuring Moroccan Dirham (MAD) pricing, multi-language support, and integrated payment APIs.

## Features

### 🛍️ Core E-Commerce Features
- **Product Management**: Browse, search, and filter products by category
- **Shopping Cart**: Add/remove items, update quantities
- **Checkout System**: Multi-step checkout process
- **Order Management**: Order history and confirmation tracking
- **Stock Management**: Real-time inventory tracking
- **Sales Reports**: Comprehensive sales analytics and top sellers

### 💰 Payment Integration
- **Stripe API**: Secure card payment processing
- **WhatsApp Integration**: Order placement via WhatsApp messaging
- **Multi-Currency Support**: All prices displayed in Moroccan Dirham (MAD)
- Conversion rate: 1 EUR = 10.5 MAD

### 🌍 Internationalization
- **Multi-Language Support**: Translation utilities for:
  - English (EN)
  - French (FR)
  - Arabic (AR)
- Powered by Google Translate API

### 📊 Admin Features
- Django admin interface for product management
- Stock level monitoring
- Sales tracking and reporting

## Technology Stack

- **Backend**: Django 6.0.3
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, JavaScript
- **Payment**: Stripe API
- **Translation**: Google Translate (googletrans)
- **Image Processing**: Pillow
- **Python**: 3.14+

## Installation & Setup

### Prerequisites
- Python 3.10+
- pip package manager
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/bilaldafir/clothing-store-django.git
cd clothing-store-django
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# or
source venv/bin/activate  # On macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Settings
Edit `clothing_store/clothing_store/settings.py`:
```python
# Add your Stripe keys
STRIPE_PUBLIC_KEY = 'pk_test_your_key_here'
STRIPE_SECRET_KEY = 'sk_test_your_key_here'

# Add your WhatsApp number
WHATSAPP_NUMBER = '+212600000000'
```

### 5. Run Database Migrations
```bash
cd clothing_store
python manage.py migrate
```

### 6. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 7. Run Development Server
```bash
python manage.py runserver
```

Access the application at: `http://127.0.0.1:8000/`

## Project Structure

```
clothing-store-django/
├── clothing_store/              # Main Django project
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Main URL configuration
│   ├── wsgi.py                 # WSGI config
│   └── asgi.py                 # ASGI config
├── store/                       # Main app
│   ├── models.py               # Database models
│   ├── views.py                # View functions & APIs
│   ├── urls.py                 # App URL routes
│   ├── utils.py                # Translation utilities
│   ├── templates/store/        # HTML templates
│   │   ├── home.html
│   │   ├── product_list.html
│   │   ├── product_detail.html
│   │   ├── cart.html
│   │   ├── checkout.html
│   │   ├── stock_list.html
│   │   ├── sales_report.html
│   │   └── order_confirmation.html
│   └── static/store/           # CSS & static files
├── db.sqlite3                  # SQLite database
├── manage.py                   # Django management script
└── README.md                   # This file
```

## API Endpoints

### Payment APIs

#### Create Stripe Payment Intent
- **URL**: `POST /api/payment-intent/`
- **Description**: Creates a payment intent for card transactions
- **Response**: 
```json
{
  "client_secret": "pi_1234567890_secret_abcdef"
}
```

#### Generate WhatsApp Order Link
- **URL**: `GET /api/whatsapp-order/`
- **Description**: Generates a WhatsApp URL with pre-filled order details
- **Response**:
```json
{
  "whatsapp_url": "https://wa.me/212600000000?text=..."
}
```

### Main URLs

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Homepage with featured products |
| Products | `/products/` | All products with filtering |
| Product Detail | `/product/<id>/` | Individual product page |
| Cart | `/cart/` | Shopping cart view |
| Checkout | `/checkout/` | Checkout & payment selection |
| Stock | `/stocks/` | Inventory management |
| Reports | `/reports/` | Sales analytics |

## Database Models

### Product
- name, category, size, price, stock, description, image, created_at

### Category
- name, description

### Cart
- session_key, created_at, updated_at
- Methods: `get_total()`, `get_total_mad()`, `get_item_count()`

### CartItem
- cart, product, quantity, size
- Methods: `get_subtotal()`, `get_subtotal_mad()`

### Sale
- client, product, quantity, total_price, date, notes

### Client
- name, email, phone, created_at

## Usage Examples

### Add Product to Cart
```python
# In views
cart = get_or_create_cart(request)
item, created = CartItem.objects.create(
    cart=cart,
    product=Product.objects.get(id=1),
    quantity=2,
    size='M'
)
```

### Translate Text
```python
from store.utils import translate_to_french, translate_to_arabic

french_text = translate_to_french("Hello World")
arabic_text = translate_to_arabic("Hello World")
```

### Get Price in MAD
```python
# In templates
{{ product.price_mad }} MAD
{{ cart.get_total_mad }} MAD
```

## Configuration

### WhatsApp Business Setup
1. Create a WhatsApp Business Account
2. Get your WhatsApp API number
3. Update `WHATSAPP_NUMBER` in settings.py

### Stripe Setup
1. Create a Stripe account at https://stripe.com
2. Get your test keys from the dashboard
3. Update `STRIPE_PUBLIC_KEY` and `STRIPE_SECRET_KEY` in settings.py

### Google Translate (for translations)
- Auto-configured via googletrans library
- No additional setup required

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Collecting Static Files
```bash
python manage.py collectstatic
```

## Security Considerations

- ⚠️ **Never commit** `db.sqlite3` or `.env` files
- ⚠️ **Never share** SECRET_KEY, API keys, or sensitive settings
- ⚠️ Use environment variables for sensitive configuration in production
- Enable CSRF protection (already enabled by default)
- Use HTTPS in production

## Deployment

For production deployment:
1. Set `DEBUG = False` in settings.py
2. Update `ALLOWED_HOSTS` with your domain
3. Use a production database (PostgreSQL recommended)
4. Configure static files serving
5. Use a production WSGI server (Gunicorn/uWSGI)
6. Set up SSL/TLS certificates

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support & Contact

- **Store Name**: DAFIRDEROUI
- **Year**: 2026
- **Email**: Contact through GitHub issues
- **Repository**: https://github.com/bilaldafir/clothing-store-django

## Changelog

### Version 1.0.0 (April 2026)
- Initial release
- Multi-language support (EN, FR, AR)
- Moroccan Dirham pricing
- Stripe payment integration
- WhatsApp ordering
- Admin interface
- Product catalog with filtering
- Shopping cart & checkout
- Sales reporting

## Future Enhancements

- [ ] User authentication & profiles
- [ ] Order tracking
- [ ] Email notifications
- [ ] SMS notifications
- [ ] Advanced analytics dashboard
- [ ] Product reviews & ratings
- [ ] Wishlist functionality
- [ ] Mobile app
- [ ] API REST framework
- [ ] Docker containerization

---

**Made with ❤️ for DAFIRDEROUI Clothing Store**