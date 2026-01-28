"""Partner Routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.partner_service import (
    PartnerService, PartnerContactService, PartnerLocationService
)
import logging

bp = Blueprint('partners', __name__, url_prefix='/api/v1/partners')
logger = logging.getLogger(__name__)


@bp.route('', methods=['GET'])
def get_all_partners():
    """Get all partners with pagination"""
    try:
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        status = request.args.get('status', type=str)
        
        partners, total = PartnerService.get_all_partners(page, size, status)
        
        return jsonify({
            'data': [partner.to_dict() for partner in partners],
            'total': total,
            'page': page,
            'size': size
        }), 200
    except Exception as e:
        logger.error(f"Error fetching partners: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>', methods=['GET'])
def get_partner(partner_id):
    """Get partner by ID"""
    try:
        partner = PartnerService.get_partner_by_id(partner_id)
        
        if not partner:
            return jsonify({'error': 'Partner not found'}), 404
        
        return jsonify(partner.to_dict()), 200
    except Exception as e:
        logger.error(f"Error fetching partner: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/active', methods=['GET'])
def get_active_partners():
    """Get all active partners"""
    try:
        partners = PartnerService.get_active_partners()
        
        return jsonify({
            'data': [partner.to_dict() for partner in partners],
            'total': len(partners)
        }), 200
    except Exception as e:
        logger.error(f"Error fetching active partners: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/search', methods=['GET'])
def search_partners():
    """Search partners"""
    try:
        search_term = request.args.get('q', '', type=str)
        page = request.args.get('page', 0, type=int)
        size = request.args.get('size', 20, type=int)
        
        if not search_term:
            return jsonify({'error': 'Search term is required'}), 400
        
        partners, total = PartnerService.search_partners(search_term, page, size)
        
        return jsonify({
            'data': [partner.to_dict() for partner in partners],
            'total': total,
            'page': page,
            'size': size,
            'search_term': search_term
        }), 200
    except Exception as e:
        logger.error(f"Error searching partners: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('', methods=['POST'])
@jwt_required()
def create_partner():
    """Create new partner"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        partner = PartnerService.create_partner(data)
        
        return jsonify(partner.to_dict()), 201
    except Exception as e:
        logger.error(f"Error creating partner: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>', methods=['PUT'])
@jwt_required()
def update_partner(partner_id):
    """Update partner"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        partner = PartnerService.update_partner(partner_id, data)
        
        if not partner:
            return jsonify({'error': 'Partner not found'}), 404
        
        return jsonify(partner.to_dict()), 200
    except Exception as e:
        logger.error(f"Error updating partner: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>', methods=['DELETE'])
@jwt_required()
def delete_partner(partner_id):
    """Delete partner"""
    try:
        success = PartnerService.delete_partner(partner_id)
        
        if not success:
            return jsonify({'error': 'Partner not found'}), 404
        
        return jsonify({'message': 'Partner deleted successfully'}), 200
    except Exception as e:
        logger.error(f"Error deleting partner: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>/approve', methods=['POST'])
@jwt_required()
def approve_partner(partner_id):
    """Approve partner"""
    try:
        current_user_id = get_jwt_identity()
        partner = PartnerService.approve_partner(partner_id, current_user_id)
        
        if not partner:
            return jsonify({'error': 'Partner not found'}), 404
        
        return jsonify(partner.to_dict()), 200
    except Exception as e:
        logger.error(f"Error approving partner: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>/reject', methods=['POST'])
@jwt_required()
def reject_partner(partner_id):
    """Reject partner"""
    try:
        partner = PartnerService.reject_partner(partner_id)
        
        if not partner:
            return jsonify({'error': 'Partner not found'}), 404
        
        return jsonify(partner.to_dict()), 200
    except Exception as e:
        logger.error(f"Error rejecting partner: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>/contacts', methods=['GET'])
def get_partner_contacts(partner_id):
    """Get partner contacts"""
    try:
        contacts = PartnerContactService.get_partner_contacts(partner_id)
        
        return jsonify({
            'data': [contact.to_dict() for contact in contacts],
            'total': len(contacts)
        }), 200
    except Exception as e:
        logger.error(f"Error fetching partner contacts: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>/contacts', methods=['POST'])
@jwt_required()
def add_partner_contact(partner_id):
    """Add contact to partner"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        contact = PartnerContactService.add_contact(partner_id, data)
        
        return jsonify(contact.to_dict()), 201
    except Exception as e:
        logger.error(f"Error adding partner contact: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>/locations', methods=['GET'])
def get_partner_locations(partner_id):
    """Get partner locations"""
    try:
        locations = PartnerLocationService.get_partner_locations(partner_id)
        
        return jsonify({
            'data': [location.to_dict() for location in locations],
            'total': len(locations)
        }), 200
    except Exception as e:
        logger.error(f"Error fetching partner locations: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/<int:partner_id>/locations', methods=['POST'])
@jwt_required()
def add_partner_location(partner_id):
    """Add location to partner"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        location = PartnerLocationService.add_location(partner_id, data)
        
        return jsonify(location.to_dict()), 201
    except Exception as e:
        logger.error(f"Error adding partner location: {str(e)}")
        return jsonify({'error': str(e)}), 500
