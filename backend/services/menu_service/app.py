from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

app = Flask(__name__)
CORS(app)

# In-memory database for menus
menus_db = {
    1: {
        'id': 1,
        'restaurant_id': 1,
        'name': 'Chocolate Croissant',
        'price': 35000,
        'description': 'Delicious chocolate filled croissant',
        'created_at': datetime.now().isoformat()
    },
    2: {
        'id': 2,
        'restaurant_id': 1,
        'name': 'Strawberry Tart',
        'price': 45000,
        'description': 'Fresh strawberry tart with cream',
        'created_at': datetime.now().isoformat()
    },
    3: {
        'id': 3,
        'restaurant_id': 1,
        'name': 'Vanilla Donut',
        'price': 25000,
        'description': 'Soft vanilla glazed donut',
        'created_at': datetime.now().isoformat()
    },
    4: {
        'id': 4,
        'restaurant_id': 1,
        'name': 'Matcha Cake',
        'price': 55000,
        'description': 'Japanese inspired matcha cake',
        'created_at': datetime.now().isoformat()
    }
}

# Counter for next menu ID
next_menu_id = 5


# ==================== MENU ENDPOINTS ====================

@app.route('/menus', methods=['GET'])
def get_menus():
    """Get all menu items"""
    return jsonify({
        'success': True,
        'data': list(menus_db.values()),
        'count': len(menus_db)
    }), 200


@app.route('/menus/<int:menu_id>', methods=['GET'])
def get_menu(menu_id):
    """Get specific menu item"""
    if menu_id not in menus_db:
        return jsonify({
            'success': False,
            'message': f'Menu {menu_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'data': menus_db[menu_id]
    }), 200


@app.route('/menus/restaurant/<int:restaurant_id>', methods=['GET'])
def get_restaurant_menus(restaurant_id):
    """Get all menus for a specific restaurant"""
    restaurant_menus = [menu for menu in menus_db.values() 
                       if menu['restaurant_id'] == restaurant_id]
    
    return jsonify({
        'success': True,
        'data': restaurant_menus,
        'count': len(restaurant_menus)
    }), 200


@app.route('/menus', methods=['POST'])
def create_menu():
    """Create new menu item"""
    global next_menu_id
    
    data = request.get_json()
    
    # Validation
    if not data.get('name') or not data.get('price') or not data.get('restaurant_id'):
        return jsonify({
            'success': False,
            'message': 'Missing required fields: name, price, restaurant_id'
        }), 400
    
    menu = {
        'id': next_menu_id,
        'restaurant_id': data.get('restaurant_id'),
        'name': data.get('name'),
        'price': data.get('price'),
        'description': data.get('description', ''),
        'created_at': datetime.now().isoformat()
    }
    
    menus_db[next_menu_id] = menu
    next_menu_id += 1
    
    return jsonify({
        'success': True,
        'message': 'Menu created successfully',
        'data': menu
    }), 201


@app.route('/menus/<int:menu_id>', methods=['PUT'])
def update_menu(menu_id):
    """Update menu item"""
    if menu_id not in menus_db:
        return jsonify({
            'success': False,
            'message': f'Menu {menu_id} not found'
        }), 404
    
    data = request.get_json()
    
    if data.get('name'):
        menus_db[menu_id]['name'] = data.get('name')
    if data.get('price'):
        menus_db[menu_id]['price'] = data.get('price')
    if data.get('description'):
        menus_db[menu_id]['description'] = data.get('description')
    if data.get('restaurant_id'):
        menus_db[menu_id]['restaurant_id'] = data.get('restaurant_id')
    
    return jsonify({
        'success': True,
        'message': 'Menu updated successfully',
        'data': menus_db[menu_id]
    }), 200


@app.route('/menus/<int:menu_id>', methods=['DELETE'])
def delete_menu(menu_id):
    """Delete menu item"""
    if menu_id not in menus_db:
        return jsonify({
            'success': False,
            'message': f'Menu {menu_id} not found'
        }), 404
    
    deleted = menus_db.pop(menu_id)
    
    return jsonify({
        'success': True,
        'message': 'Menu deleted successfully',
        'data': deleted
    }), 200


# ==================== VALIDATION ENDPOINT ====================

@app.route('/menus/<int:menu_id>/validate', methods=['GET'])
def validate_menu(menu_id):
    """Validate if menu exists and get its details (called by Order Service)"""
    if menu_id not in menus_db:
        return jsonify({
            'success': False,
            'valid': False,
            'message': f'Menu {menu_id} not found'
        }), 404
    
    return jsonify({
        'success': True,
        'valid': True,
        'data': menus_db[menu_id]
    }), 200


# ==================== HEALTH CHECK ====================

@app.route('/health', methods=['GET'])
def health_check():
    """Menu Service health check"""
    return jsonify({
        'status': 'healthy',
        'service': 'Menu Service'
    }), 200


@app.route('/', methods=['GET'])
def index():
    """Service info"""
    return jsonify({
        'name': 'Menu Service',
        'version': '1.0.0',
        'role': 'Provider',
        'description': 'Manages menu items for Pastry Delivery'
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003, debug=True)
