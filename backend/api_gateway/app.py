from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from flask_cors import CORS
from datetime import timedelta
import os
from dotenv import load_dotenv
import requests

load_dotenv()

app = Flask(__name__)
CORS(app)

# JWT Configuration
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your_secret_key_pastry_delivery_2025')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)
jwt = JWTManager(app)

# Service URLs
CUSTOMER_SERVICE_URL = os.getenv('CUSTOMER_SERVICE_URL', 'http://localhost:5001')
RESTAURANT_SERVICE_URL = os.getenv('RESTAURANT_SERVICE_URL', 'http://localhost:5002')
MENU_SERVICE_URL = os.getenv('MENU_SERVICE_URL', 'http://localhost:5003')
ORDER_SERVICE_URL = os.getenv('ORDER_SERVICE_URL', 'http://localhost:5004')

# ==================== AUTH ENDPOINTS ====================

@app.route('/api/auth/login', methods=['POST'])
def login():
    """
    Login endpoint to get JWT token
    Expected JSON: {"username": "admin", "password": "password"}
    """
    data = request.get_json()
    
    # Simple authentication (in production, use proper validation)
    if data.get('username') == 'admin' and data.get('password') == 'password':
        access_token = create_access_token(identity='admin')
        return jsonify({
            'success': True,
            'token': access_token,
            'message': 'Login successful'
        }), 200
    
    return jsonify({
        'success': False,
        'message': 'Invalid credentials'
    }), 401


@app.route('/api/auth/verify', methods=['GET'])
@jwt_required()
def verify_token():
    """Verify if token is valid"""
    current_user = get_jwt_identity()
    return jsonify({
        'success': True,
        'message': 'Token is valid',
        'user': current_user
    }), 200


# ==================== CUSTOMER ENDPOINTS ====================

@app.route('/api/customers', methods=['GET'])
@jwt_required()
def get_customers():
    """Get all customers from Customer Service"""
    try:
        response = requests.get(f'{CUSTOMER_SERVICE_URL}/customers')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/customers/<int:customer_id>', methods=['GET'])
@jwt_required()
def get_customer(customer_id):
    """Get specific customer"""
    try:
        response = requests.get(f'{CUSTOMER_SERVICE_URL}/customers/{customer_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/customers', methods=['POST'])
@jwt_required()
def create_customer():
    """Create new customer"""
    try:
        data = request.get_json()
        response = requests.post(f'{CUSTOMER_SERVICE_URL}/customers', json=data)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/customers/<int:customer_id>', methods=['PUT'])
@jwt_required()
def update_customer(customer_id):
    """Update customer"""
    try:
        data = request.get_json()
        response = requests.put(f'{CUSTOMER_SERVICE_URL}/customers/{customer_id}', json=data)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/customers/<int:customer_id>', methods=['DELETE'])
@jwt_required()
def delete_customer(customer_id):
    """Delete customer"""
    try:
        response = requests.delete(f'{CUSTOMER_SERVICE_URL}/customers/{customer_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ==================== RESTAURANT ENDPOINTS ====================

@app.route('/api/restaurants', methods=['GET'])
@jwt_required()
def get_restaurants():
    """Get all restaurants"""
    try:
        response = requests.get(f'{RESTAURANT_SERVICE_URL}/restaurants')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/restaurants/<int:restaurant_id>', methods=['GET'])
@jwt_required()
def get_restaurant(restaurant_id):
    """Get specific restaurant"""
    try:
        response = requests.get(f'{RESTAURANT_SERVICE_URL}/restaurants/{restaurant_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/restaurants', methods=['POST'])
@jwt_required()
def create_restaurant():
    """Create new restaurant"""
    try:
        data = request.get_json()
        response = requests.post(f'{RESTAURANT_SERVICE_URL}/restaurants', json=data)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/restaurants/<int:restaurant_id>', methods=['PUT'])
@jwt_required()
def update_restaurant(restaurant_id):
    """Update restaurant"""
    try:
        data = request.get_json()
        response = requests.put(f'{RESTAURANT_SERVICE_URL}/restaurants/{restaurant_id}', json=data)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/restaurants/<int:restaurant_id>', methods=['DELETE'])
@jwt_required()
def delete_restaurant(restaurant_id):
    """Delete restaurant"""
    try:
        response = requests.delete(f'{RESTAURANT_SERVICE_URL}/restaurants/{restaurant_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ==================== MENU ENDPOINTS ====================

@app.route('/api/menus', methods=['GET'])
@jwt_required()
def get_menus():
    """Get all menu items"""
    try:
        response = requests.get(f'{MENU_SERVICE_URL}/menus')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/menus/<int:menu_id>', methods=['GET'])
@jwt_required()
def get_menu(menu_id):
    """Get specific menu item"""
    try:
        response = requests.get(f'{MENU_SERVICE_URL}/menus/{menu_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/menus/restaurant/<int:restaurant_id>', methods=['GET'])
@jwt_required()
def get_restaurant_menus(restaurant_id):
    """Get menus for specific restaurant"""
    try:
        response = requests.get(f'{MENU_SERVICE_URL}/menus/restaurant/{restaurant_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/menus', methods=['POST'])
@jwt_required()
def create_menu():
    """Create new menu item"""
    try:
        data = request.get_json()
        response = requests.post(f'{MENU_SERVICE_URL}/menus', json=data)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/menus/<int:menu_id>', methods=['PUT'])
@jwt_required()
def update_menu(menu_id):
    """Update menu item"""
    try:
        data = request.get_json()
        response = requests.put(f'{MENU_SERVICE_URL}/menus/{menu_id}', json=data)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/menus/<int:menu_id>', methods=['DELETE'])
@jwt_required()
def delete_menu(menu_id):
    """Delete menu item"""
    try:
        response = requests.delete(f'{MENU_SERVICE_URL}/menus/{menu_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ==================== ORDER ENDPOINTS ====================

@app.route('/api/orders', methods=['GET'])
@jwt_required()
def get_orders():
    """Get all orders"""
    try:
        response = requests.get(f'{ORDER_SERVICE_URL}/orders')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/orders/<int:order_id>', methods=['GET'])
@jwt_required()
def get_order(order_id):
    """Get specific order"""
    try:
        response = requests.get(f'{ORDER_SERVICE_URL}/orders/{order_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/orders/customer/<int:customer_id>', methods=['GET'])
@jwt_required()
def get_customer_orders(customer_id):
    """Get orders for specific customer"""
    try:
        response = requests.get(f'{ORDER_SERVICE_URL}/orders/customer/{customer_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/orders', methods=['POST'])
@jwt_required()
def create_order():
    """Create new order"""
    try:
        data = request.get_json()
        response = requests.post(f'{ORDER_SERVICE_URL}/orders', json=data)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/orders/<int:order_id>', methods=['PUT'])
@jwt_required()
def update_order(order_id):
    """Update order status"""
    try:
        data = request.get_json()
        response = requests.put(f'{ORDER_SERVICE_URL}/orders/{order_id}', json=data)
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/orders/<int:order_id>', methods=['DELETE'])
@jwt_required()
def delete_order(order_id):
    """Cancel order"""
    try:
        response = requests.delete(f'{ORDER_SERVICE_URL}/orders/{order_id}')
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ==================== HEALTH CHECK ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """API Gateway health check"""
    return jsonify({
        'status': 'healthy',
        'message': 'API Gateway is running'
    }), 200


@app.route('/', methods=['GET'])
def index():
    """API Gateway info"""
    return jsonify({
        'name': 'Pastry Delivery API Gateway',
        'version': '1.0.0',
        'description': 'Microservices API Gateway for Pastry Food Delivery',
        'auth': 'JWT',
        'services': {
            'customer': f'{CUSTOMER_SERVICE_URL}',
            'restaurant': f'{RESTAURANT_SERVICE_URL}',
            'menu': f'{MENU_SERVICE_URL}',
            'order': f'{ORDER_SERVICE_URL}'
        }
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5005, debug=True)
