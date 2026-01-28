"""Offer Service"""

from app import db
from app.models import Offer, OfferStatus
from datetime import datetime
from sqlalchemy import and_

class OfferService:
    """Service for offer management"""
    
    @staticmethod
    def get_all_offers(page=0, size=20, status=None, category_id=None):
        """Get paginated list of offers"""
        query = Offer.query.filter_by(status=OfferStatus.ACTIVE if not status else OfferStatus[status])
        
        if category_id:
            query = query.filter_by(category_id=category_id)
        
        # Order by priority and start date
        query = query.order_by(Offer.priority.desc(), Offer.start_date.desc())
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()
    
    @staticmethod
    def get_offer_by_id(offer_id):
        """Get offer by ID"""
        return Offer.query.get(offer_id)
    
    @staticmethod
    def get_offers_by_partner(partner_id, page=0, size=20):
        """Get offers by partner ID"""
        query = Offer.query.filter_by(partner_id=partner_id)
        query = query.order_by(Offer.start_date.desc())
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()
    
    @staticmethod
    def get_offers_by_category(category_id, page=0, size=20):
        """Get offers by category ID"""
        query = Offer.query.filter_by(category_id=category_id, status=OfferStatus.ACTIVE)
        query = query.order_by(Offer.priority.desc(), Offer.start_date.desc())
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()
    
    @staticmethod
    def create_offer(offer_data):
        """Create new offer"""
        offer = Offer(
            partner_id=offer_data.get('partner_id'),
            category_id=offer_data.get('category_id'),
            offer_title=offer_data.get('offer_title'),
            offer_title_ar=offer_data.get('offer_title_ar'),
            offer_description=offer_data.get('offer_description'),
            offer_description_ar=offer_data.get('offer_description_ar'),
            offer_terms=offer_data.get('offer_terms'),
            offer_terms_ar=offer_data.get('offer_terms_ar'),
            discount_percentage=offer_data.get('discount_percentage'),
            discount_amount=offer_data.get('discount_amount'),
            discount_description=offer_data.get('discount_description'),
            offer_type=offer_data.get('offer_type', 'DISCOUNT'),
            offer_image_url=offer_data.get('offer_image_url'),
            offer_brochure_url=offer_data.get('offer_brochure_url'),
            status=offer_data.get('status', 'ACTIVE'),
            valid_online=offer_data.get('valid_online', True),
            valid_instore=offer_data.get('valid_instore', True),
            max_redemptions=offer_data.get('max_redemptions'),
            priority=offer_data.get('priority', 0),
            start_date=offer_data.get('start_date'),
            end_date=offer_data.get('end_date')
        )
        
        db.session.add(offer)
        db.session.commit()
        return offer
    
    @staticmethod
    def update_offer(offer_id, offer_data):
        """Update existing offer"""
        offer = Offer.query.get(offer_id)
        
        if not offer:
            return None
        
        for key, value in offer_data.items():
            if value is not None and hasattr(offer, key):
                setattr(offer, key, value)
        
        offer.updated_at = datetime.utcnow()
        db.session.commit()
        return offer
    
    @staticmethod
    def delete_offer(offer_id):
        """Delete offer"""
        offer = Offer.query.get(offer_id)
        
        if not offer:
            return False
        
        db.session.delete(offer)
        db.session.commit()
        return True
    
    @staticmethod
    def change_offer_status(offer_id, status):
        """Change offer status"""
        offer = Offer.query.get(offer_id)
        
        if not offer:
            return None
        
        offer.status = OfferStatus[status]
        offer.updated_at = datetime.utcnow()
        db.session.commit()
        return offer
    
    @staticmethod
    def increment_redemption_count(offer_id):
        """Increment redemption count"""
        offer = Offer.query.get(offer_id)
        
        if not offer:
            return None
        
        if offer.max_redemptions is None or offer.current_redemptions < offer.max_redemptions:
            offer.current_redemptions += 1
            db.session.commit()
        
        return offer
    
    @staticmethod
    def search_offers(search_term, page=0, size=20):
        """Search offers by title or description"""
        query = Offer.query.filter(
            (Offer.offer_title.ilike(f'%{search_term}%')) |
            (Offer.offer_description.ilike(f'%{search_term}%')) |
            (Offer.offer_title_ar.ilike(f'%{search_term}%'))
        )
        query = query.filter_by(status=OfferStatus.ACTIVE)
        
        offset = page * size
        return query.limit(size).offset(offset).all(), query.count()
