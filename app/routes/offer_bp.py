"""Offer Routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.offer_service import OfferService
from app.models import Offer, Category
from app import db
import logging

# Create blueprints for both offers and categories
bp = Blueprint('offers', __name__, url_prefix='/api/v1/offers')
categories_bp = Blueprint('categories', __name__, url_prefix='/api/v1/categories')
logger = logging.getLogger(__name__)


@bp.route('', methods=['GET'])
def get_all_offers():
    """Get all offers with pagination"""
    try:
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        status = request.args.get('status', type=str)
        category_id = request.args.get('category_id', type=int)
        
        offers, total = OfferService.get_all_offers(page, size, status, category_id)
        
        return jsonify({
            'data': [offer.to_dict() for offer in offers],
            'total': total,
            'page': page,
            'size': size
        }), 200
    except Exception as e:
        logger.error(f"Error fetching offers: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:offer_id>', methods=['GET'])
def get_offer(offer_id):
    """Get offer by ID"""
    try:
        offer = OfferService.get_offer_by_id(offer_id)
        
        if not offer:
            return jsonify({'error': 'Offer not found'}), 404
        
        return jsonify(offer.to_dict()), 200
    except Exception as e:
        logger.error(f"Error fetching offer: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/category/<int:category_id>', methods=['GET'])
def get_offers_by_category(category_id):
    """Get offers by category"""
    try:
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        
        offers, total = OfferService.get_offers_by_category(category_id, page, size)
        
        return jsonify({
            'data': [offer.to_dict() for offer in offers],
            'total': total,
            'page': page,
            'size': size
        }), 200
    except Exception as e:
        logger.error(f"Error fetching offers by category: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/partner/<int:partner_id>', methods=['GET'])
def get_offers_by_partner(partner_id):
    """Get offers by partner"""
    try:
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        
        offers, total = OfferService.get_offers_by_partner(partner_id, page, size)
        
        return jsonify({
            'data': [offer.to_dict() for offer in offers],
            'total': total,
            'page': page,
            'size': size
        }), 200
    except Exception as e:
        logger.error(f"Error fetching offers by partner: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/search', methods=['GET'])
def search_offers():
    """Search offers"""
    try:
        search_term = request.args.get('q', '', type=str)
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        
        if not search_term:
            return jsonify({'error': 'Search term is required'}), 400
        
        offers, total = OfferService.search_offers(search_term, page, size)
        
        return jsonify({
            'data': [offer.to_dict() for offer in offers],
            'total': total,
            'page': page,
            'size': size,
            'search_term': search_term
        }), 200
    except Exception as e:
        logger.error(f"Error searching offers: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('', methods=['POST'])
@jwt_required()
def create_offer():
    """Create new offer"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        offer = OfferService.create_offer(data)
        
        return jsonify(offer.to_dict()), 201
    except Exception as e:
        logger.error(f"Error creating offer: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:offer_id>', methods=['PUT'])
@jwt_required()
def update_offer(offer_id):
    """Update offer"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        offer = OfferService.update_offer(offer_id, data)
        
        if not offer:
            return jsonify({'error': 'Offer not found'}), 404
        
        return jsonify(offer.to_dict()), 200
    except Exception as e:
        logger.error(f"Error updating offer: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:offer_id>', methods=['DELETE'])
@jwt_required()
def delete_offer(offer_id):
    """Delete offer"""
    try:
        success = OfferService.delete_offer(offer_id)
        
        if not success:
            return jsonify({'error': 'Offer not found'}), 404
        
        return jsonify({'message': 'Offer deleted successfully'}), 200
    except Exception as e:
        logger.error(f"Error deleting offer: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:offer_id>/status', methods=['PATCH'])
@jwt_required()
def change_offer_status(offer_id):
    """Change offer status"""
    try:
        data = request.get_json()
        status = data.get('status')
        
        if not status:
            return jsonify({'error': 'Status is required'}), 400
        
        offer = OfferService.change_offer_status(offer_id, status)
        
        if not offer:
            return jsonify({'error': 'Offer not found'}), 404
        
        return jsonify(offer.to_dict()), 200
    except Exception as e:
        logger.error(f"Error changing offer status: {str(e)}")
        return jsonify({'error': str(e)}), 500

# Categories endpoints
@categories_bp.route('', methods=['GET'])
def get_all_categories():
    """Get all categories"""
    try:
        categories = db.session.query(Category).filter_by(is_active=True).all()
        
        return jsonify({
            'data': [category.to_dict() if hasattr(category, 'to_dict') else {
                'id': category.id,
                'category_name': category.category_name,
                'category_name_ar': category.category_name_ar,
                'category_description': category.category_description,
                'category_image_url': category.category_image_url,
                'is_active': category.is_active,
                'display_order': category.display_order,
                'created_at': category.created_at.isoformat() if hasattr(category.created_at, 'isoformat') else str(category.created_at),
                'updated_at': category.updated_at.isoformat() if hasattr(category.updated_at, 'isoformat') else str(category.updated_at),
            } for category in categories],
            'total': len(categories)
        }), 200
    except Exception as e:
        logger.error(f"Error fetching categories: {str(e)}")
        return jsonify({'error': str(e)}), 500


@categories_bp.route('/<int:category_id>', methods=['GET'])
def get_category(category_id):
    """Get category by ID"""
    try:
        category = db.session.query(Category).filter_by(id=category_id).first()
        
        if not category:
            return jsonify({'error': 'Category not found'}), 404
        
        return jsonify({
            'id': category.id,
            'category_name': category.category_name,
            'category_name_ar': category.category_name_ar,
            'category_description': category.category_description,
            'category_image_url': category.category_image_url,
            'is_active': category.is_active,
            'display_order': category.display_order,
            'created_at': category.created_at.isoformat() if hasattr(category.created_at, 'isoformat') else str(category.created_at),
            'updated_at': category.updated_at.isoformat() if hasattr(category.updated_at, 'isoformat') else str(category.updated_at),
        }), 200
    except Exception as e:
        logger.error(f"Error fetching category: {str(e)}")
        return jsonify({'error': str(e)}), 500