"""Partner Service"""

from app import db
from app.models import Partner, ContractStatus, PartnerContact, PartnerLocation
from datetime import datetime

class PartnerService:
    """Service for partner management"""
    
    @staticmethod
    def get_all_partners(page=0, size=20, status=None):
        """Get paginated list of partners"""
        query = Partner.query.filter_by(is_active=True)
        
        if status:
            query = query.filter_by(contract_status=ContractStatus[status])
        
        query = query.order_by(Partner.registration_date.desc())
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()
    
    @staticmethod
    def get_partner_by_id(partner_id):
        """Get partner by ID"""
        return Partner.query.get(partner_id)
    
    @staticmethod
    def get_active_partners():
        """Get all active partners"""
        return Partner.query.filter_by(is_active=True, contract_status=ContractStatus.ACTIVE).all()
    
    @staticmethod
    def create_partner(partner_data):
        """Create new partner"""
        partner = Partner(
            company_name=partner_data.get('company_name'),
            company_name_ar=partner_data.get('company_name_ar'),
            business_type=partner_data.get('business_type'),
            business_details=partner_data.get('business_details'),
            business_details_ar=partner_data.get('business_details_ar'),
            logo_url=partner_data.get('logo_url'),
            contact_email=partner_data.get('contact_email'),
            contact_phone=partner_data.get('contact_phone'),
            contact_website=partner_data.get('contact_website'),
            contract_status=partner_data.get('contract_status', 'PENDING'),
            contract_start_date=partner_data.get('contract_start_date'),
            contract_end_date=partner_data.get('contract_end_date'),
            rating=partner_data.get('rating', 0.0)
        )
        
        db.session.add(partner)
        db.session.commit()
        return partner
    
    @staticmethod
    def update_partner(partner_id, partner_data):
        """Update existing partner"""
        partner = Partner.query.get(partner_id)
        
        if not partner:
            return None
        
        for key, value in partner_data.items():
            if value is not None and hasattr(partner, key):
                setattr(partner, key, value)
        
        partner.updated_at = datetime.utcnow()
        db.session.commit()
        return partner
    
    @staticmethod
    def delete_partner(partner_id):
        """Delete partner (soft delete)"""
        partner = Partner.query.get(partner_id)
        
        if not partner:
            return False
        
        partner.is_active = False
        partner.updated_at = datetime.utcnow()
        db.session.commit()
        return True
    
    @staticmethod
    def approve_partner(partner_id, approved_by):
        """Approve partner contract"""
        partner = Partner.query.get(partner_id)
        
        if not partner:
            return None
        
        partner.contract_status = ContractStatus.ACTIVE
        partner.approval_date = datetime.utcnow()
        partner.approved_by = approved_by
        db.session.commit()
        return partner
    
    @staticmethod
    def reject_partner(partner_id):
        """Reject partner contract"""
        partner = Partner.query.get(partner_id)
        
        if not partner:
            return None
        
        partner.contract_status = ContractStatus.TERMINATED
        db.session.commit()
        return partner
    
    @staticmethod
    def update_partner_rating(partner_id, rating):
        """Update partner rating"""
        partner = Partner.query.get(partner_id)
        
        if not partner:
            return None
        
        partner.rating = rating
        partner.updated_at = datetime.utcnow()
        db.session.commit()
        return partner
    
    @staticmethod
    def search_partners(search_term, page=0, size=20):
        """Search partners by name or business type"""
        query = Partner.query.filter(
            (Partner.company_name.ilike(f'%{search_term}%')) |
            (Partner.business_type.ilike(f'%{search_term}%')) |
            (Partner.contact_email.ilike(f'%{search_term}%'))
        )
        query = query.filter_by(is_active=True)
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()


class PartnerContactService:
    """Service for partner contact management"""
    
    @staticmethod
    def add_contact(partner_id, contact_data):
        """Add contact to partner"""
        contact = PartnerContact(
            partner_id=partner_id,
            contact_name=contact_data.get('contact_name'),
            contact_phone=contact_data.get('contact_phone'),
            contact_email=contact_data.get('contact_email'),
            contact_designation=contact_data.get('contact_designation'),
            is_primary=contact_data.get('is_primary', False)
        )
        
        db.session.add(contact)
        db.session.commit()
        return contact
    
    @staticmethod
    def get_partner_contacts(partner_id):
        """Get all contacts for a partner"""
        return PartnerContact.query.filter_by(partner_id=partner_id).all()
    
    @staticmethod
    def update_contact(contact_id, contact_data):
        """Update contact"""
        contact = PartnerContact.query.get(contact_id)
        
        if not contact:
            return None
        
        for key, value in contact_data.items():
            if value is not None and hasattr(contact, key):
                setattr(contact, key, value)
        
        contact.updated_at = datetime.utcnow()
        db.session.commit()
        return contact
    
    @staticmethod
    def delete_contact(contact_id):
        """Delete contact"""
        contact = PartnerContact.query.get(contact_id)
        
        if not contact:
            return False
        
        db.session.delete(contact)
        db.session.commit()
        return True


class PartnerLocationService:
    """Service for partner location management"""
    
    @staticmethod
    def add_location(partner_id, location_data):
        """Add location to partner"""
        location = PartnerLocation(
            partner_id=partner_id,
            location_name=location_data.get('location_name'),
            address=location_data.get('address'),
            city=location_data.get('city'),
            country=location_data.get('country'),
            latitude=location_data.get('latitude'),
            longitude=location_data.get('longitude'),
            phone=location_data.get('phone'),
            opening_hours=location_data.get('opening_hours'),
            is_primary=location_data.get('is_primary', False)
        )
        
        db.session.add(location)
        db.session.commit()
        return location
    
    @staticmethod
    def get_partner_locations(partner_id):
        """Get all locations for a partner"""
        return PartnerLocation.query.filter_by(partner_id=partner_id).all()
    
    @staticmethod
    def update_location(location_id, location_data):
        """Update location"""
        location = PartnerLocation.query.get(location_id)
        
        if not location:
            return None
        
        for key, value in location_data.items():
            if value is not None and hasattr(location, key):
                setattr(location, key, value)
        
        location.updated_at = datetime.utcnow()
        db.session.commit()
        return location
    
    @staticmethod
    def delete_location(location_id):
        """Delete location"""
        location = PartnerLocation.query.get(location_id)
        
        if not location:
            return False
        
        db.session.delete(location)
        db.session.commit()
        return True
