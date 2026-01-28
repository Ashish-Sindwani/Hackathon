"""Database Models"""

from app import db
from datetime import datetime
from enum import Enum

# Enums
class OfferType(str, Enum):
    """Offer Types"""
    DISCOUNT = "DISCOUNT"
    SPECIAL = "SPECIAL"
    BUNDLE = "BUNDLE"
    CASHBACK = "CASHBACK"


class OfferStatus(str, Enum):
    """Offer Status"""
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    EXPIRED = "EXPIRED"
    SUSPENDED = "SUSPENDED"


class ContractStatus(str, Enum):
    """Contract Status"""
    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    TERMINATED = "TERMINATED"


class UserRole(str, Enum):
    """User Roles"""
    ADMIN = "ADMIN"
    PARTNER = "PARTNER"
    CUSTOMER = "CUSTOMER"
    MANAGER = "MANAGER"


# Association table for many-to-many relationships
user_roles = db.Table('user_roles',
    db.Column('user_id', db.Integer, db.ForeignKey('user.id'), primary_key=True),
    db.Column('role_id', db.Integer, db.ForeignKey('role.id'), primary_key=True)
)

partner_categories = db.Table('partner_categories',
    db.Column('partner_id', db.Integer, db.ForeignKey('partner.id'), primary_key=True),
    db.Column('category_id', db.Integer, db.ForeignKey('category.id'), primary_key=True)
)


class Category(db.Model):
    """Category Model"""
    __tablename__ = 'category'
    
    id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(db.String(255), nullable=False, unique=True)
    category_name_ar = db.Column(db.String(255))
    category_description = db.Column(db.Text)
    category_image_url = db.Column(db.String(500))
    is_active = db.Column(db.Boolean, default=True)
    display_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    offers = db.relationship('Offer', backref='category', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'category_name': self.category_name,
            'category_name_ar': self.category_name_ar,
            'category_description': self.category_description,
            'category_image_url': self.category_image_url,
            'is_active': self.is_active,
            'display_order': self.display_order,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class Partner(db.Model):
    """Partner Model"""
    __tablename__ = 'partner'
    
    id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(255), nullable=False)
    company_name_ar = db.Column(db.String(255))
    business_type = db.Column(db.String(100))
    business_details = db.Column(db.Text)
    business_details_ar = db.Column(db.Text)
    logo_url = db.Column(db.String(500))
    contact_email = db.Column(db.String(255))
    contact_phone = db.Column(db.String(20))
    contact_website = db.Column(db.String(500))
    contract_status = db.Column(db.Enum(ContractStatus), default=ContractStatus.PENDING)
    contract_start_date = db.Column(db.Date)
    contract_end_date = db.Column(db.Date)
    registration_date = db.Column(db.DateTime, default=datetime.utcnow)
    approval_date = db.Column(db.DateTime)
    approved_by = db.Column(db.String(255))
    rating = db.Column(db.Float, default=0.0)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    offers = db.relationship('Offer', backref='partner', lazy=True, cascade='all, delete-orphan')
    contacts = db.relationship('PartnerContact', backref='partner', lazy=True, cascade='all, delete-orphan')
    locations = db.relationship('PartnerLocation', backref='partner', lazy=True, cascade='all, delete-orphan')
    categories = db.relationship('Category', secondary=partner_categories, lazy='subquery')
    
    def to_dict(self):
        return {
            'id': self.id,
            'company_name': self.company_name,
            'company_name_ar': self.company_name_ar,
            'business_type': self.business_type,
            'business_details': self.business_details,
            'logo_url': self.logo_url,
            'contact_email': self.contact_email,
            'contact_phone': self.contact_phone,
            'contact_website': self.contact_website,
            'contract_status': self.contract_status.value if self.contract_status else None,
            'contract_start_date': self.contract_start_date.isoformat() if self.contract_start_date else None,
            'contract_end_date': self.contract_end_date.isoformat() if self.contract_end_date else None,
            'registration_date': self.registration_date.isoformat(),
            'approval_date': self.approval_date.isoformat() if self.approval_date else None,
            'rating': self.rating,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class PartnerContact(db.Model):
    """Partner Contact Model"""
    __tablename__ = 'partner_contact'
    
    id = db.Column(db.Integer, primary_key=True)
    partner_id = db.Column(db.Integer, db.ForeignKey('partner.id'), nullable=False)
    contact_name = db.Column(db.String(255), nullable=False)
    contact_phone = db.Column(db.String(20))
    contact_email = db.Column(db.String(255))
    contact_designation = db.Column(db.String(100))
    is_primary = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'partner_id': self.partner_id,
            'contact_name': self.contact_name,
            'contact_phone': self.contact_phone,
            'contact_email': self.contact_email,
            'contact_designation': self.contact_designation,
            'is_primary': self.is_primary
        }


class PartnerLocation(db.Model):
    """Partner Location Model"""
    __tablename__ = 'partner_location'
    
    id = db.Column(db.Integer, primary_key=True)
    partner_id = db.Column(db.Integer, db.ForeignKey('partner.id'), nullable=False)
    location_name = db.Column(db.String(255))
    address = db.Column(db.Text)
    city = db.Column(db.String(100))
    country = db.Column(db.String(100))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    phone = db.Column(db.String(20))
    opening_hours = db.Column(db.String(500))
    is_primary = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'partner_id': self.partner_id,
            'location_name': self.location_name,
            'address': self.address,
            'city': self.city,
            'country': self.country,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'phone': self.phone,
            'opening_hours': self.opening_hours,
            'is_primary': self.is_primary
        }


class Offer(db.Model):
    """Offer Model"""
    __tablename__ = 'offer'
    
    id = db.Column(db.Integer, primary_key=True)
    partner_id = db.Column(db.Integer, db.ForeignKey('partner.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    offer_title = db.Column(db.String(255), nullable=False)
    offer_title_ar = db.Column(db.String(255))
    offer_description = db.Column(db.Text)
    offer_description_ar = db.Column(db.Text)
    offer_terms = db.Column(db.Text)
    offer_terms_ar = db.Column(db.Text)
    discount_percentage = db.Column(db.Integer)
    discount_amount = db.Column(db.Float)
    discount_description = db.Column(db.String(255))
    offer_type = db.Column(db.Enum(OfferType), default=OfferType.DISCOUNT)
    offer_image_url = db.Column(db.String(500))
    offer_brochure_url = db.Column(db.String(500))
    status = db.Column(db.Enum(OfferStatus), default=OfferStatus.ACTIVE)
    start_date = db.Column(db.DateTime, default=datetime.utcnow)
    end_date = db.Column(db.DateTime)
    valid_online = db.Column(db.Boolean, default=True)
    valid_instore = db.Column(db.Boolean, default=True)
    max_redemptions = db.Column(db.Integer)
    current_redemptions = db.Column(db.Integer, default=0)
    priority = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    redemptions = db.relationship('OfferRedemption', backref='offer', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'partner_id': self.partner_id,
            'category_id': self.category_id,
            'offer_title': self.offer_title,
            'offer_title_ar': self.offer_title_ar,
            'offer_description': self.offer_description,
            'offer_terms': self.offer_terms,
            'discount_percentage': self.discount_percentage,
            'discount_amount': self.discount_amount,
            'discount_description': self.discount_description,
            'offer_type': self.offer_type.value if self.offer_type else None,
            'offer_image_url': self.offer_image_url,
            'offer_brochure_url': self.offer_brochure_url,
            'status': self.status.value if self.status else None,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'valid_online': self.valid_online,
            'valid_instore': self.valid_instore,
            'max_redemptions': self.max_redemptions,
            'current_redemptions': self.current_redemptions,
            'priority': self.priority,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class OfferRedemption(db.Model):
    """Offer Redemption Model"""
    __tablename__ = 'offer_redemption'
    
    id = db.Column(db.Integer, primary_key=True)
    offer_id = db.Column(db.Integer, db.ForeignKey('offer.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    redemption_code = db.Column(db.String(50), unique=True)
    redemption_date = db.Column(db.DateTime, default=datetime.utcnow)
    redemption_location = db.Column(db.String(255))
    redemption_amount = db.Column(db.Float)
    status = db.Column(db.String(50), default='REDEEMED')
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'offer_id': self.offer_id,
            'user_id': self.user_id,
            'redemption_code': self.redemption_code,
            'redemption_date': self.redemption_date.isoformat() if self.redemption_date else None,
            'redemption_location': self.redemption_location,
            'redemption_amount': self.redemption_amount,
            'status': self.status
        }


class User(db.Model):
    """User Model"""
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    is_active = db.Column(db.Boolean, default=True)
    email_verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    
    # Relationships
    roles = db.relationship('Role', secondary=user_roles, backref='users', lazy='subquery')
    redemptions = db.relationship('OfferRedemption', backref='user', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'phone': self.phone,
            'is_active': self.is_active,
            'email_verified': self.email_verified,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'roles': [role.name for role in self.roles]
        }


class Role(db.Model):
    """Role Model"""
    __tablename__ = 'role'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    permissions = db.relationship('Permission', backref='role', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'permissions': [perm.name for perm in self.permissions]
        }


class Permission(db.Model):
    """Permission Model"""
    __tablename__ = 'permission'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.String(255))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'role_id': self.role_id
        }
