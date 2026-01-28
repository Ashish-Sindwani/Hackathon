"""Authentication Routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity
from app.services.user_service import UserService
from app.services.auth_service import AuthService
import logging

bp = Blueprint('auth', __name__, url_prefix='/api/v1/auth')
logger = logging.getLogger(__name__)


@bp.route('/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        # Check required fields
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        # Check if email already exists
        if not AuthService.check_email_available(data.get('email')):
            return jsonify({'error': 'Email already registered'}), 400
        
        # Check if username is available
        if not AuthService.check_username_available(data.get('username')):
            return jsonify({'error': 'Username already taken'}), 400
        
        # Create user
        user = UserService.create_user(data)
        
        if not user:
            return jsonify({'error': 'Failed to create user'}), 500
        
        return jsonify({
            'message': 'User registered successfully',
            'user': user.to_dict()
        }), 201
    except Exception as e:
        logger.error(f"Error registering user: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/login', methods=['POST'])
def login():
    """User login"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        username_or_email = data.get('username_or_email') or data.get('username') or data.get('email')
        password = data.get('password')
        
        if not username_or_email or not password:
            return jsonify({'error': 'Username/email and password are required'}), 400
        
        # Authenticate user
        user = AuthService.authenticate_user(username_or_email, password)
        
        if not user:
            return jsonify({'error': 'Invalid username/email or password'}), 401
        
        # Create tokens
        access_token = create_access_token(identity=user.id)
        refresh_token = create_refresh_token(identity=user.id)
        
        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': user.to_dict()
        }), 200
    except Exception as e:
        logger.error(f"Error logging in: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    """Refresh access token"""
    try:
        user_id = get_jwt_identity()
        user = UserService.get_user_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        access_token = create_access_token(identity=user.id)
        
        return jsonify({
            'access_token': access_token
        }), 200
    except Exception as e:
        logger.error(f"Error refreshing token: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/verify-email', methods=['POST'])
@jwt_required()
def verify_email():
    """Verify user email"""
    try:
        user_id = get_jwt_identity()
        
        success = UserService.verify_email(user_id)
        
        if not success:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({'message': 'Email verified successfully'}), 200
    except Exception as e:
        logger.error(f"Error verifying email: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/check-email', methods=['GET'])
def check_email():
    """Check if email is available"""
    try:
        email = request.args.get('email')
        
        if not email:
            return jsonify({'error': 'Email parameter is required'}), 400
        
        available = AuthService.check_email_available(email)
        
        return jsonify({
            'email': email,
            'available': available
        }), 200
    except Exception as e:
        logger.error(f"Error checking email: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/check-username', methods=['GET'])
def check_username():
    """Check if username is available"""
    try:
        username = request.args.get('username')
        
        if not username:
            return jsonify({'error': 'Username parameter is required'}), 400
        
        available = AuthService.check_username_available(username)
        
        return jsonify({
            'username': username,
            'available': available
        }), 200
    except Exception as e:
        logger.error(f"Error checking username: {str(e)}")
        return jsonify({'error': str(e)}), 500
