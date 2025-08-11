from config import mysql
from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
from models.user_model import (
    get_all_users, get_user_by_id,
    insert_user, update_user, delete_user
)

user_bp = Blueprint('user', __name__)

@user_bp.route('/users', methods=['GET'])
@cross_origin()
def fetch_users():
    """
    Get all users
    ---
    tags:
      - Users
    responses:
      200:
        description: List of all users
        examples:
          application/json: [{"id": 1, "name": "John Doe", "email": "john@example.com"}]
    """
    try:
        rows = get_all_users()
        users = [{'id': row[0], 'name': row[1], 'email': row[2]} for row in rows]
        return jsonify(users), 200
    except Exception as e:
        return jsonify({'error': f'Failed to fetch users: {str(e)}'}), 500

@user_bp.route('/user', methods=['POST'])
@cross_origin()
def create_user():
    """
    Create a new user
    ---
    tags:
      - Users
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - name
            - email
          properties:
            name:
              type: string
              example: John Doe
            email:
              type: string
              example: john@example.com
    responses:
      200:
        description: User created successfully
    """
    try:
        data = request.get_json()
        
        # Validate input data
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        if 'name' not in data or 'email' not in data:
            return jsonify({'error': 'Name and email are required'}), 400
        
        if not data['name'].strip() or not data['email'].strip():
            return jsonify({'error': 'Name and email cannot be empty'}), 400
        
        insert_user(data['name'].strip(), data['email'].strip())
        return jsonify({'message': 'User added successfully'}), 201
    except Exception as e:
        return jsonify({'error': f'Failed to create user: {str(e)}'}), 500

@user_bp.route('/user/<int:user_id>', methods=['GET'])
@cross_origin()
def get_user(user_id):
    """
    Get a user by ID
    ---
    tags:
      - Users
    parameters:
      - in: path
        name: user_id
        type: integer
        required: true
    responses:
      200:
        description: A single user
        examples:
          application/json: {"id": 1, "name": "John Doe", "email": "john@example.com"}
      404:
        description: User not found
    """
    try:
        row = get_user_by_id(user_id)
        if row:
            user = {'id': row[0], 'name': row[1], 'email': row[2]}
            return jsonify(user), 200
        else:
            return jsonify({'error': 'User not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Failed to get user: {str(e)}'}), 500

@user_bp.route('/user/<int:user_id>', methods=['PUT'])
@cross_origin()
def update_user_route(user_id):
    """
    Update a user by ID
    ---
    tags:
      - Users
    parameters:
      - in: path
        name: user_id
        type: integer
        required: true
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - name
            - email
          properties:
            name:
              type: string
              example: Jane Doe
            email:
              type: string
              example: jane@example.com
    responses:
      200:
        description: User updated successfully
    """
    try:
        data = request.get_json()
        
        # Validate input data
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        if 'name' not in data or 'email' not in data:
            return jsonify({'error': 'Name and email are required'}), 400
        
        if not data['name'].strip() or not data['email'].strip():
            return jsonify({'error': 'Name and email cannot be empty'}), 400
        
        # Check if user exists first
        existing_user = get_user_by_id(user_id)
        if not existing_user:
            return jsonify({'error': 'User not found'}), 404
        
        update_user(user_id, data['name'].strip(), data['email'].strip())
        return jsonify({'message': 'User updated successfully'}), 200
    except Exception as e:
        return jsonify({'error': f'Failed to update user: {str(e)}'}), 500

@user_bp.route('/user/<int:user_id>', methods=['DELETE'])
@cross_origin()
def delete_user_route(user_id):
    """
    Delete a user by ID
    ---
    tags:
      - Users
    parameters:
      - in: path
        name: user_id
        type: integer
        required: true
    responses:
      200:
        description: User deleted successfully
    """
    try:
        # Check if user exists first
        existing_user = get_user_by_id(user_id)
        if not existing_user:
            return jsonify({'error': 'User not found'}), 404
        
        delete_user(user_id)
        return jsonify({'message': 'User deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': f'Failed to delete user: {str(e)}'}), 500

@user_bp.route('/health', methods=['GET'])
@cross_origin()
def health_check():
    """
    Health check endpoint
    """
    try:
        # Test database connection by trying to get users
        get_all_users()
        return jsonify({
            'status': 'Server is running!', 
            'message': 'API is working properly',
            'database': 'Connected'
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'Server is running but database has issues', 
            'message': f'Database error: {str(e)}',
            'database': 'Error'
        }), 500