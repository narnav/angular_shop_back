from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

# Initialize Flask app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///shop.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Initialize extensions
CORS(app)

# Import models (db is created in models.py)
from models import db, Product, Order, OrderItem
db.init_app(app)

# Import routes
from routes import register_routes

# Register all routes
register_routes(app, db)

# Create tables
with app.app_context():
    db.create_all()
    # Initialize with sample data if database is empty
    if Product.query.count() == 0:
        from seed_data import seed_products
        seed_products(db)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
