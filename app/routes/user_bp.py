"""User Routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.user_service import UserService
import logging

bp = Blueprint('users', __name__, url_prefix='/api/v1/users')
logger = logging.getLogger(__name__)


@bp.route('', methods=['GET'])
@jwt_required()
def get_all_users():
    """Get all users with pagination"""
    try:
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        
        users, total = UserService.get_all_users(page, size)
        
        return jsonify({
            'data': [user.to_dict() for user in users],
            'total': total,
            'page': page,
            'size': size
        }), 200
    except Exception as e:
        logger.error(f"Error fetching users: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    """Get user by ID"""
    try:
        user = UserService.get_user_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify(user.to_dict()), 200
    except Exception as e:
        logger.error(f"Error fetching user: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/profile', methods=['GET'])
@jwt_required()
def get_current_user_profile():
    """Get current user profile"""
    try:
        user_id = get_jwt_identity()
        user = UserService.get_user_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify(user.to_dict()), 200
    except Exception as e:
        logger.error(f"Error fetching user profile: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:user_id>', methods=['PUT'])
@jwt_required()
def update_user(user_id):
    """Update user"""
    try:
        current_user_id = get_jwt_identity()
        
        # Users can only update their own profile unless they are admin
        if current_user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        user = UserService.update_user(user_id, data)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify(user.to_dict()), 200
    except Exception as e:
        logger.error(f"Error updating user: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:user_id>/change-password', methods=['POST'])
@jwt_required()
def change_password(user_id):
    """Change user password"""
    try:
        current_user_id = get_jwt_identity()
        
        # Users can only change their own password
        if current_user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.get_json()
        current_password = data.get('current_password')
        new_password = data.get('new_password')
        
        if not current_password or not new_password:
            return jsonify({'error': 'Current password and new password are required'}), 400
        
        success = UserService.change_password(user_id, current_password, new_password)
        
        if not success:
            return jsonify({'error': 'Invalid current password'}), 400
        
        return jsonify({'message': 'Password changed successfully'}), 200
    except Exception as e:
        logger.error(f"Error changing password: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:user_id>/deactivate', methods=['POST'])
@jwt_required()
def deactivate_user(user_id):
    """Deactivate user account"""
    try:
        current_user_id = get_jwt_identity()
        
        # Users can only deactivate their own account
        if current_user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        success = UserService.deactivate_user(user_id)
        
        if not success:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({'message': 'User account deactivated successfully'}), 200
    except Exception as e:
        logger.error(f"Error deactivating user: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/search', methods=['GET'])
@jwt_required()
def search_users():
    """Search users"""
    try:
        search_term = request.args.get('q', '', type=str)
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        
        if not search_term:
            return jsonify({'error': 'Search term is required'}), 400
        
        users, total = UserService.search_users(search_term, page, size)
        
        return jsonify({
            'data': [user.to_dict() for user in users],
            'total': total,
            'page': page,
            'size': size,
            'search_term': search_term
        }), 200
    except Exception as e:
        logger.error(f"Error searching users: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:user_id>/redemptions', methods=['GET'])
@jwt_required()
def get_user_redemptions(user_id):
    """Get user's offer redemptions"""
    try:
        current_user_id = get_jwt_identity()
        
        # Users can only view their own redemptions
        if current_user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        
        redemptions, total = UserService.get_user_redemptions(user_id, page, size)
        
        return jsonify({
            'data': [redemption.to_dict() for redemption in redemptions],
            'total': total,
            'page': page,
            'size': size
        }), 200
    except Exception as e:
        logger.error(f"Error fetching user redemptions: {str(e)}")
        return jsonify({'error': str(e)}), 500
