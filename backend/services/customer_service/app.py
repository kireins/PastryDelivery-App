from flask import Flask, jsonify, request
from flask_cors import CORS
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

app = Flask(__name__)
CORS(app)

# In-memory database for customers
customers_db = {
    1: {
        'id': 1,
        'name': 'John Doe',
        'email': 'john@example.com',
        'phone': '081234567890',
        'created_at': datetime.now().isoformat()
    },
    2: {
        'id': 2,
        'name': 'Jane Smith',
        'email': 'jane@example.com',
        'phone': '082345678901',
        'created_at': datetime.now().isoformat()
    }
}

# Counter for next customer ID
next_customer_id = 3


# ==================== CUSTOMER ENDPOINTS ====================

@app.route('/customers', methods=['GET'])
def get_customers():
    """Get all customers"""
    return jsonify({
        'success': True,
        'data': list(customers_db.values()),
        'count': len(customers_db)
    }), 200


@app.route('/customers/<int:customer_id>', methods=['GET'])
def get_customer(customer_id):
    """Get specific customer"""
    if customer_id not in customers_db:
        return jsonify({
            'success': False,
            'message': f'Customer {customer_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'data': customers_db[customer_id]
    }), 200


@app.route('/customers', methods=['POST'])
def create_customer():
    """Create new customer"""
    global next_customer_id
    
    data = request.get_json()
    
    # Validation
    if not data.get('name') or not data.get('email') or not data.get('phone'):
        return jsonify({
            'success': False,
            'message': 'Missing required fields: name, email, phone'
        }), 400
    
    customer = {
        'id': next_customer_id,
        'name': data.get('name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'created_at': datetime.now().isoformat()
    }
    
    customers_db[next_customer_id] = customer
    next_customer_id += 1
    
    return jsonify({
        'success': True,
        'message': 'Customer created successfully',
        'data': customer
    }), 201


@app.route('/customers/<int:customer_id>', methods=['PUT'])
def update_customer(customer_id):
    """Update customer"""
    if customer_id not in customers_db:
        return jsonify({
            'success': False,
            'message': f'Customer {customer_id} not found'
        }), 404
    
    data = request.get_json()
    
    if data.get('name'):
        customers_db[customer_id]['name'] = data.get('name')
    if data.get('email'):
        customers_db[customer_id]['email'] = data.get('email')
    if data.get('phone'):
        customers_db[customer_id]['phone'] = data.get('phone')
    
    return jsonify({
        'success': True,
        'message': 'Customer updated successfully',
        'data': customers_db[customer_id]
    }), 200


@app.route('/customers/<int:customer_id>', methods=['DELETE'])
def delete_customer(customer_id):
    """Delete customer"""
    if customer_id not in customers_db:
        return jsonify({
            'success': False,
            'message': f'Customer {customer_id} not found'
        }), 404
    
    deleted = customers_db.pop(customer_id)
    
    return jsonify({
        'success': True,
        'message': 'Customer deleted successfully',
        'data': deleted
    }), 200


# ==================== HEALTH CHECK ====================

@app.route('/health', methods=['GET'])
def health_check():
    """Customer Service health check"""
    return jsonify({
        'status': 'healthy',
        'service': 'Customer Service'
    }), 200


@app.route('/', methods=['GET'])
def index():
    """Service info"""
    return jsonify({
        'name': 'Customer Service',
        'version': '1.0.0',
        'role': 'Provider',
        'description': 'Manages customer data for Pastry Delivery'
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
