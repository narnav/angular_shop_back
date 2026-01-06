# Angular Shop Backend API

Flask-based REST API backend for the Angular Shop application with SQLite database.

## Features

- RESTful API endpoints for products and orders
- SQLite database for data persistence
- CORS enabled for Angular frontend integration
- Automatic database seeding with sample products

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python app.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### Products

- `GET /api/products` - Get all products (supports ?category and ?search query params)
- `GET /api/products/<id>` - Get product by ID
- `POST /api/products` - Create new product
- `PUT /api/products/<id>` - Update product
- `DELETE /api/products/<id>` - Delete product
- `GET /api/categories` - Get all categories

### Orders

- `GET /api/orders` - Get all orders
- `GET /api/orders/<id>` - Get order by ID
- `POST /api/orders` - Create new order
- `PUT /api/orders/<id>` - Update order status
- `DELETE /api/orders/<id>` - Delete order

### Health Check

- `GET /api/health` - Check API status

## Database

The application uses SQLite database (`shop.db`) which is created automatically on first run with sample product data.

## Models

### Product
- id
- name
- description
- price
- image_url
- category
- in_stock
- created_at

### Order
- id
- customer_first_name
- customer_last_name
- customer_email
- customer_phone
- shipping_address
- shipping_city
- shipping_state
- shipping_zip_code
- total_amount
- status
- created_at
- items (relationship to OrderItem)

### OrderItem
- id
- order_id
- product_id
- quantity
- price
