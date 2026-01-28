"""User Service"""

from app import db
from app.models import User, Role, OfferRedemption
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class UserService:
    """Service for user management"""
    
    @staticmethod
    def get_all_users(page=0, size=20):
        """Get paginated list of users"""
        query = User.query.filter_by(is_active=True)
        query = query.order_by(User.created_at.desc())
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        return User.query.get(user_id)
    
    @staticmethod
    def get_user_by_email(email):
        """Get user by email"""
        return User.query.filter_by(email=email).first()
    
    @staticmethod
    def get_user_by_username(username):
        """Get user by username"""
        return User.query.filter_by(username=username).first()
    
    @staticmethod
    def create_user(user_data):
        """Create new user"""
        # Check if user already exists
        if User.query.filter_by(email=user_data.get('email')).first():
            return None
        
        if User.query.filter_by(username=user_data.get('username')).first():
            return None
        
        user = User(
            username=user_data.get('username'),
            email=user_data.get('email'),
            password_hash=generate_password_hash(user_data.get('password')),
            first_name=user_data.get('first_name'),
            last_name=user_data.get('last_name'),
            phone=user_data.get('phone')
        )
        
        db.session.add(user)
        db.session.commit()
        return user
    
    @staticmethod
    def update_user(user_id, user_data):
        """Update existing user"""
        user = User.query.get(user_id)
        
        if not user:
            return None
        
        for key, value in user_data.items():
            if value is not None and hasattr(user, key) and key != 'password':
                setattr(user, key, value)
        
        user.updated_at = datetime.utcnow()
        db.session.commit()
        return user
    
    @staticmethod
    def change_password(user_id, current_password, new_password):
        """Change user password"""
        user = User.query.get(user_id)
        
        if not user:
            return False
        
        if not check_password_hash(user.password_hash, current_password):
            return False
        
        user.password_hash = generate_password_hash(new_password)
        user.updated_at = datetime.utcnow()
        db.session.commit()
        return True
    
    @staticmethod
    def verify_password(user_id, password):
        """Verify user password"""
        user = User.query.get(user_id)
        
        if not user:
            return False
        
        return check_password_hash(user.password_hash, password)
    
    @staticmethod
    def deactivate_user(user_id):
        """Deactivate user account"""
        user = User.query.get(user_id)
        
        if not user:
            return False
        
        user.is_active = False
        user.updated_at = datetime.utcnow()
        db.session.commit()
        return True
    
    @staticmethod
    def activate_user(user_id):
        """Activate user account"""
        user = User.query.get(user_id)
        
        if not user:
            return False
        
        user.is_active = True
        user.updated_at = datetime.utcnow()
        db.session.commit()
        return True
    
    @staticmethod
    def verify_email(user_id):
        """Verify user email"""
        user = User.query.get(user_id)
        
        if not user:
            return False
        
        user.email_verified = True
        user.updated_at = datetime.utcnow()
        db.session.commit()
        return True
    
    @staticmethod
    def update_last_login(user_id):
        """Update user last login timestamp"""
        user = User.query.get(user_id)
        
        if not user:
            return False
        
        user.last_login = datetime.utcnow()
        db.session.commit()
        return True
    
    @staticmethod
    def add_role(user_id, role_id):
        """Add role to user"""
        user = User.query.get(user_id)
        role = Role.query.get(role_id)
        
        if not user or not role:
            return False
        
        if role not in user.roles:
            user.roles.append(role)
            db.session.commit()
        
        return True
    
    @staticmethod
    def remove_role(user_id, role_id):
        """Remove role from user"""
        user = User.query.get(user_id)
        role = Role.query.get(role_id)
        
        if not user or not role:
            return False
        
        if role in user.roles:
            user.roles.remove(role)
            db.session.commit()
        
        return True
    
    @staticmethod
    def get_user_redemptions(user_id, page=0, size=20):
        """Get user's offer redemptions"""
        query = OfferRedemption.query.filter_by(user_id=user_id)
        query = query.order_by(OfferRedemption.redemption_date.desc())
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()
    
    @staticmethod
    def search_users(search_term, page=0, size=20):
        """Search users by name, email or username"""
        query = User.query.filter(
            (User.username.ilike(f'%{search_term}%')) |
            (User.email.ilike(f'%{search_term}%')) |
            (User.first_name.ilike(f'%{search_term}%')) |
            (User.last_name.ilike(f'%{search_term}%'))
        )
        query = query.filter_by(is_active=True)
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()
