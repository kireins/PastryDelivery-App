from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime
import requests
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

# Service URLs
CUSTOMER_SERVICE_URL = os.getenv('CUSTOMER_SERVICE_URL', 'http://localhost:5001')
RESTAURANT_SERVICE_URL = os.getenv('RESTAURANT_SERVICE_URL', 'http://localhost:5002')
MENU_SERVICE_URL = os.getenv('MENU_SERVICE_URL', 'http://localhost:5003')

# In-memory database for orders
orders_db = {
    1: {
        'id': 1,
        'customer_id': 1,
        'restaurant_id': 1,
        'items': [
            {'menu_id': 1, 'quantity': 2, 'price': 35000}
        ],
        'total_price': 70000,
        'status': 'pending',
        'delivery_address': 'Jl. Merdeka No. 1, Jakarta',
        'payment_method': 'cash',
        'created_at': datetime.now().isoformat()
    }
}

# Counter for next order ID
next_order_id = 2


# ==================== ORDER ENDPOINTS ====================

@app.route('/orders', methods=['GET'])
def get_orders():
    """Get all orders"""
    return jsonify({
        'success': True,
        'data': list(orders_db.values()),
        'count': len(orders_db)
    }), 200


@app.route('/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    """Get specific order"""
    if order_id not in orders_db:
        return jsonify({
            'success': False,
            'message': f'Order {order_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'data': orders_db[order_id]
    }), 200


@app.route('/orders/customer/<int:customer_id>', methods=['GET'])
def get_customer_orders(customer_id):
    """Get all orders for a specific customer"""
    customer_orders = [order for order in orders_db.values() 
                      if order['customer_id'] == customer_id]
    
    return jsonify({
        'success': True,
        'data': customer_orders,
        'count': len(customer_orders)
    }), 200


@app.route('/orders', methods=['POST'])
def create_order():
    """
    Create new order
    This is a CONSUMER endpoint that validates data from other services
    """
    global next_order_id
    
    data = request.get_json()
    
    # Validation
    if not data.get('customer_id') or not data.get('restaurant_id') or not data.get('items'):
        return jsonify({
            'success': False,
            'message': 'Missing required fields: customer_id, restaurant_id, items'
        }), 400
    
    customer_id = data.get('customer_id')
    restaurant_id = data.get('restaurant_id')
    items = data.get('items')  # Array of {menu_id, quantity}
    
    # ==================== VALIDATE CUSTOMER (Call Customer Service) ====================
    try:
        customer_response = requests.get(f'{CUSTOMER_SERVICE_URL}/customers/{customer_id}')
        if customer_response.status_code != 200:
            return jsonify({
                'success': False,
                'message': f'Customer {customer_id} not found'
            }), 404
        customer_data = customer_response.json().get('data')
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error validating customer: {str(e)}'
        }), 500
    
    # ==================== VALIDATE RESTAURANT (Call Restaurant Service) ====================
    try:
        restaurant_response = requests.get(f'{RESTAURANT_SERVICE_URL}/restaurants/{restaurant_id}')
        if restaurant_response.status_code != 200:
            return jsonify({
                'success': False,
                'message': f'Restaurant {restaurant_id} not found'
            }), 404
        restaurant_data = restaurant_response.json().get('data')
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error validating restaurant: {str(e)}'
        }), 500
    
    # ==================== VALIDATE MENU ITEMS (Call Menu Service) ====================
    total_price = 0
    validated_items = []
    
    try:
        for item in items:
            menu_id = item.get('menu_id')
            quantity = item.get('quantity', 1)
            
            menu_response = requests.get(f'{MENU_SERVICE_URL}/menus/{menu_id}')
            if menu_response.status_code != 200:
                return jsonify({
                    'success': False,
                    'message': f'Menu {menu_id} not found'
                }), 404
            
            menu_data = menu_response.json().get('data')
            item_total = menu_data['price'] * quantity
            total_price += item_total
            
            validated_items.append({
                'menu_id': menu_id,
                'quantity': quantity,
                'price': menu_data['price'],
                'name': menu_data['name']
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error validating menu items: {str(e)}'
        }), 500
    
    # ==================== CREATE ORDER ====================
    
    order = {
        'id': next_order_id,
        'customer_id': customer_id,
        'restaurant_id': restaurant_id,
        'items': validated_items,
        'total_price': total_price,
        'status': data.get('status', 'pending'),
        'delivery_address': data.get('delivery_address', ''),
        'payment_method': data.get('payment_method', 'cash'),
        'customer_name': customer_data.get('name'),
        'restaurant_name': restaurant_data.get('name'),
        'created_at': datetime.now().isoformat()
    }
    
    orders_db[next_order_id] = order
    next_order_id += 1
    
    return jsonify({
        'success': True,
        'message': 'Order created successfully',
        'data': order
    }), 201


@app.route('/orders/<int:order_id>', methods=['PUT'])
def update_order(order_id):
    """Update order status"""
    if order_id not in orders_db:
        return jsonify({
            'success': False,
            'message': f'Order {order_id} not found'
        }), 404
    
    data = request.get_json()
    
    if data.get('status'):
        orders_db[order_id]['status'] = data.get('status')
    if data.get('delivery_address'):
        orders_db[order_id]['delivery_address'] = data.get('delivery_address')
    if data.get('payment_method'):
        orders_db[order_id]['payment_method'] = data.get('payment_method')
    
    return jsonify({
        'success': True,
        'message': 'Order updated successfully',
        'data': orders_db[order_id]
    }), 200


@app.route('/orders/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    """Cancel order"""
    if order_id not in orders_db:
        return jsonify({
            'success': False,
            'message': f'Order {order_id} not found'
        }), 404
    
    deleted = orders_db.pop(order_id)
    
    return jsonify({
        'success': True,
        'message': 'Order cancelled successfully',
        'data': deleted
    }), 200


# ==================== HEALTH CHECK ====================

@app.route('/health', methods=['GET'])
def health_check():
    """Order Service health check"""
    return jsonify({
        'status': 'healthy',
        'service': 'Order Service'
    }), 200


@app.route('/', methods=['GET'])
def index():
    """Service info"""
    return jsonify({
        'name': 'Order Service',
        'version': '1.0.0',
        'role': 'Consumer',
        'description': 'Manages orders for Pastry Delivery and validates data from other services'
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004, debug=True)
