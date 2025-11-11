from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

app = Flask(__name__)
CORS(app)

# In-memory database for restaurants
restaurants_db = {
    1: {
        'id': 1,
        'name': 'Pastry',
        'location': 'Jakarta, Indonesia',
        'cuisine': 'Pastry & Bakery',
        'created_at': datetime.now().isoformat()
    }
}

# Counter for next restaurant ID
next_restaurant_id = 2


# ==================== RESTAURANT ENDPOINTS ====================

@app.route('/restaurants', methods=['GET'])
def get_restaurants():
    """Get all restaurants"""
    return jsonify({
        'success': True,
        'data': list(restaurants_db.values()),
        'count': len(restaurants_db)
    }), 200


@app.route('/restaurants/<int:restaurant_id>', methods=['GET'])
def get_restaurant(restaurant_id):
    """Get specific restaurant"""
    if restaurant_id not in restaurants_db:
        return jsonify({
            'success': False,
            'message': f'Restaurant {restaurant_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'data': restaurants_db[restaurant_id]
    }), 200


@app.route('/restaurants', methods=['POST'])
def create_restaurant():
    """Create new restaurant"""
    global next_restaurant_id
    
    data = request.get_json()
    
    # Validation
    if not data.get('name') or not data.get('location'):
        return jsonify({
            'success': False,
            'message': 'Missing required fields: name, location'
        }), 400
    
    restaurant = {
        'id': next_restaurant_id,
        'name': data.get('name'),
        'location': data.get('location'),
        'cuisine': data.get('cuisine', ''),
        'created_at': datetime.now().isoformat()
    }
    
    restaurants_db[next_restaurant_id] = restaurant
    next_restaurant_id += 1
    
    return jsonify({
        'success': True,
        'message': 'Restaurant created successfully',
        'data': restaurant
    }), 201


@app.route('/restaurants/<int:restaurant_id>', methods=['PUT'])
def update_restaurant(restaurant_id):
    """Update restaurant"""
    if restaurant_id not in restaurants_db:
        return jsonify({
            'success': False,
            'message': f'Restaurant {restaurant_id} not found'
        }), 404
    
    data = request.get_json()
    
    if data.get('name'):
        restaurants_db[restaurant_id]['name'] = data.get('name')
    if data.get('location'):
        restaurants_db[restaurant_id]['location'] = data.get('location')
    if data.get('cuisine'):
        restaurants_db[restaurant_id]['cuisine'] = data.get('cuisine')
    
    return jsonify({
        'success': True,
        'message': 'Restaurant updated successfully',
        'data': restaurants_db[restaurant_id]
    }), 200


@app.route('/restaurants/<int:restaurant_id>', methods=['DELETE'])
def delete_restaurant(restaurant_id):
    """Delete restaurant"""
    if restaurant_id not in restaurants_db:
        return jsonify({
            'success': False,
            'message': f'Restaurant {restaurant_id} not found'
        }), 404
    
    deleted = restaurants_db.pop(restaurant_id)
    
    return jsonify({
        'success': True,
        'message': 'Restaurant deleted successfully',
        'data': deleted
    }), 200


# ==================== VALIDATION ENDPOINT ====================

@app.route('/restaurants/<int:restaurant_id>/validate', methods=['GET'])
def validate_restaurant(restaurant_id):
    """Validate if restaurant exists (called by Order Service)"""
    if restaurant_id not in restaurants_db:
        return jsonify({
            'success': False,
            'valid': False,
            'message': f'Restaurant {restaurant_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'valid': True,
        'data': restaurants_db[restaurant_id]
    }), 200


# ==================== HEALTH CHECK ====================

@app.route('/health', methods=['GET'])
def health_check():
    """Restaurant Service health check"""
    return jsonify({
        'status': 'healthy',
        'service': 'Restaurant Service'
    }), 200


@app.route('/', methods=['GET'])
def index():
    """Service info"""
    return jsonify({
        'name': 'Restaurant Service',
        'version': '1.0.0',
        'role': 'Provider',
        'description': 'Manages restaurant data for Pastry Delivery'
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)
