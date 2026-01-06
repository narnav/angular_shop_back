from models import Product

def seed_products(db):
    """Seed the database with initial product data"""
    products = [
        Product(
            name='Wireless Headphones',
            description='Premium noise-cancelling wireless headphones with 30-hour battery life',
            price=199.99,
            image_url='https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400',
            category='Electronics',
            in_stock=True
        ),
        Product(
            name='Smart Watch',
            description='Fitness tracking smartwatch with heart rate monitor and GPS',
            price=299.99,
            image_url='https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400',
            category='Electronics',
            in_stock=True
        ),
        Product(
            name='Laptop Backpack',
            description='Durable water-resistant backpack with laptop compartment',
            price=49.99,
            image_url='https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400',
            category='Accessories',
            in_stock=True
        ),
        Product(
            name='Mechanical Keyboard',
            description='RGB mechanical gaming keyboard with customizable keys',
            price=129.99,
            image_url='https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=400',
            category='Electronics',
            in_stock=True
        ),
        Product(
            name='Wireless Mouse',
            description='Ergonomic wireless mouse with precision tracking',
            price=39.99,
            image_url='https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=400',
            category='Electronics',
            in_stock=True
        ),
        Product(
            name='USB-C Hub',
            description='7-in-1 USB-C hub with HDMI, USB 3.0, and SD card reader',
            price=59.99,
            image_url='https://images.unsplash.com/photo-1625948515291-69613efd103f?w=400',
            category='Accessories',
            in_stock=True
        ),
        Product(
            name='Portable Charger',
            description='20000mAh portable power bank with fast charging',
            price=34.99,
            image_url='https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=400',
            category='Accessories',
            in_stock=False
        ),
        Product(
            name='Desk Lamp',
            description='LED desk lamp with adjustable brightness and color temperature',
            price=44.99,
            image_url='https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400',
            category='Home',
            in_stock=True
        )
    ]

    for product in products:
        db.session.add(product)

    db.session.commit()
    print(f"Seeded {len(products)} products into the database")
