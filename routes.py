from flask import jsonify, request
from models import Product, Order, OrderItem

def register_routes(app, db):

    # Products endpoints
    @app.route('/api/products', methods=['GET'])
    def get_products():
        """Get all products with optional filtering"""
        category = request.args.get('category')
        search = request.args.get('search', '').lower()

        query = Product.query

        if category and category != 'All':
            query = query.filter_by(category=category)

        if search:
            query = query.filter(
                db.or_(
                    Product.name.ilike(f'%{search}%'),
                    Product.description.ilike(f'%{search}%')
                )
            )

        products = query.all()
        return jsonify([product.to_dict() for product in products])

    @app.route('/api/products/<int:product_id>', methods=['GET'])
    def get_product(product_id):
        """Get a single product by ID"""
        product = Product.query.get_or_404(product_id)
        return jsonify(product.to_dict())

    @app.route('/api/products', methods=['POST'])
    def create_product():
        """Create a new product"""
        data = request.get_json()

        product = Product(
            name=data['name'],
            description=data['description'],
            price=data['price'],
            image_url=data['imageUrl'],
            category=data['category'],
            in_stock=data.get('inStock', True)
        )

        db.session.add(product)
        db.session.commit()

        return jsonify(product.to_dict()), 201

    @app.route('/api/products/<int:product_id>', methods=['PUT'])
    def update_product(product_id):
        """Update a product"""
        product = Product.query.get_or_404(product_id)
        data = request.get_json()

        product.name = data.get('name', product.name)
        product.description = data.get('description', product.description)
        product.price = data.get('price', product.price)
        product.image_url = data.get('imageUrl', product.image_url)
        product.category = data.get('category', product.category)
        product.in_stock = data.get('inStock', product.in_stock)

        db.session.commit()

        return jsonify(product.to_dict())

    @app.route('/api/products/<int:product_id>', methods=['DELETE'])
    def delete_product(product_id):
        """Delete a product"""
        product = Product.query.get_or_404(product_id)
        db.session.delete(product)
        db.session.commit()

        return jsonify({'message': 'Product deleted successfully'}), 200

    # Categories endpoint
    @app.route('/api/categories', methods=['GET'])
    def get_categories():
        """Get all unique categories"""
        categories = db.session.query(Product.category).distinct().all()
        return jsonify([cat[0] for cat in categories])

    # Orders endpoints
    @app.route('/api/orders', methods=['GET'])
    def get_orders():
        """Get all orders"""
        orders = Order.query.order_by(Order.created_at.desc()).all()
        return jsonify([order.to_dict() for order in orders])

    @app.route('/api/orders/<int:order_id>', methods=['GET'])
    def get_order(order_id):
        """Get a single order by ID"""
        order = Order.query.get_or_404(order_id)
        return jsonify(order.to_dict())

    @app.route('/api/orders', methods=['POST'])
    def create_order():
        """Create a new order"""
        data = request.get_json()

        # Create order
        order = Order(
            customer_first_name=data['firstName'],
            customer_last_name=data['lastName'],
            customer_email=data['email'],
            customer_phone=data['phone'],
            shipping_address=data['address'],
            shipping_city=data['city'],
            shipping_state=data['state'],
            shipping_zip_code=data['zipCode'],
            total_amount=data['totalAmount'],
            status='pending'
        )

        db.session.add(order)
        db.session.flush()  # Get the order ID

        # Create order items
        for item in data['items']:
            order_item = OrderItem(
                order_id=order.id,
                product_id=item['productId'],
                quantity=item['quantity'],
                price=item['price']
            )
            db.session.add(order_item)

        db.session.commit()

        return jsonify(order.to_dict()), 201

    @app.route('/api/orders/<int:order_id>', methods=['PUT'])
    def update_order_status(order_id):
        """Update order status"""
        order = Order.query.get_or_404(order_id)
        data = request.get_json()

        order.status = data.get('status', order.status)
        db.session.commit()

        return jsonify(order.to_dict())

    @app.route('/api/orders/<int:order_id>', methods=['DELETE'])
    def delete_order(order_id):
        """Delete an order"""
        order = Order.query.get_or_404(order_id)
        db.session.delete(order)
        db.session.commit()

        return jsonify({'message': 'Order deleted successfully'}), 200

    # Health check
    @app.route('/api/health', methods=['GET'])
    def health_check():
        """Health check endpoint"""
        return jsonify({'status': 'healthy', 'message': 'Shop API is running'})
