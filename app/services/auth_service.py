"""Authentication Service"""

from app import db
from app.models import User
from datetime import datetime
from werkzeug.security import check_password_hash

class AuthService:
    """Service for authentication"""
    
    @staticmethod
    def authenticate_user(username_or_email, password):
        """Authenticate user by username/email and password"""
        user = User.query.filter(
            (User.username == username_or_email) | (User.email == username_or_email)
        ).first()
        
        if not user or not user.is_active:
            return None
        
        if not check_password_hash(user.password_hash, password):
            return None
        
        # Update last login
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        return user
    
    @staticmethod
    def verify_user_exists(email):
        """Check if user with email exists"""
        return User.query.filter_by(email=email).first() is not None
    
    @staticmethod
    def check_email_available(email):
        """Check if email is available for registration"""
        return User.query.filter_by(email=email).first() is None
    
    @staticmethod
    def check_username_available(username):
        """Check if username is available for registration"""
        return User.query.filter_by(username=username).first() is None
