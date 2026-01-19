from flask import Blueprint, request, jsonify, render_template
from api.services.user_service import create_user, get_users, update_user, delete_user

user_bp = Blueprint('users', __name__)

@user_bp.route('/')
def index_redirect():
    # This might need to be handled in app.py or here. 
    # Since the main page is served from root /, let's keep the API routes here 
    # but the view route might be better in app.py or a 'views' blueprint.
    # For now, let's keep the API routes here.
    return render_template('index.html')

@user_bp.route('/api/users', methods=['GET', 'POST'])
def handle_users():
    if request.method == 'POST':
        data = request.json
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        new_user = create_user(data)
        if new_user:
            return jsonify(new_user), 201
        return jsonify({'error': 'Could not create user'}), 500
    
    elif request.method == 'GET':
        users = get_users()
        return jsonify(users), 200

@user_bp.route('/api/users/<user_id>', methods=['PUT', 'DELETE'])
def handle_user_id(user_id):
    if request.method == 'PUT':
        data = request.json
        updated_user = update_user(user_id, data)
        if updated_user:
            return jsonify(updated_user), 200
        return jsonify({'error': 'Could not update user'}), 500
        
    elif request.method == 'DELETE':
        success = delete_user(user_id)
        if success:
            return jsonify({'message': 'User deleted'}), 200
        return jsonify({'error': 'Could not delete user'}), 500
