from config import mysql
from flask import Blueprint, request, jsonify
from models.user_model import (
    get_all_users, get_user_by_id,
    insert_user, update_user, delete_user
)


user_bp = Blueprint('user', __name__)



@user_bp.route('/users', methods=['GET'])
def fetch_users():
    rows = get_all_users()
    users = [{'id': row[0], 'name': row[1], 'email': row[2]} for row in rows]
    return jsonify(users)

@user_bp.route('/user', methods=['POST'])
def create_user():
    data = request.get_json()
    insert_user(data['name'], data['email'])
    return jsonify({'message': 'User added successfully'})

@user_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    row = get_user_by_id(user_id)
    if row:
        user = {'id': row[0], 'name': row[1], 'email': row[2]}
        return jsonify(user)
    else:
        return jsonify({'error': 'User not found'}), 404

@user_bp.route('/user/<int:user_id>', methods=['PUT'])
def update_user_route(user_id):
    data = request.get_json()
    update_user(user_id, data['name'], data['email'])
    return jsonify({'message': 'User updated successfully'})

@user_bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user_route(user_id):
    delete_user(user_id)
    return jsonify({'message': 'User deleted successfully'})

