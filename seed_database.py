"""
DEWA Store - Database Seeding Script
Seeds the database with DEWA-themed sample data
"""

import os
import sys
from datetime import datetime, timedelta

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import (
    User, Role, Permission, Category, Offer, Partner, 
    PartnerContact, PartnerLocation, OfferRedemption
)

def seed_database():
    """Seed the database with sample DEWA data"""
    
    app = create_app('development')
    
    with app.app_context():
        # Clear existing data
        print("Clearing existing data...")
        db.session.query(OfferRedemption).delete()
        db.session.query(Offer).delete()
        db.session.query(PartnerLocation).delete()
        db.session.query(PartnerContact).delete()
        db.session.query(Partner).delete()
        db.session.query(Category).delete()
        db.session.query(User).delete()
        db.session.query(Permission).delete()
        db.session.query(Role).delete()
        db.session.commit()
        
        # 1. Create Roles First
        print("Creating roles...")
        user_role = Role(name='user', description='Regular user')
        admin_role = Role(name='admin', description='Administrator')
        
        db.session.add_all([user_role, admin_role])
        db.session.commit()
        
        # 2. Create Permissions linked to roles
        print("Creating permissions...")
        permissions = [
            Permission(name='view_offers', description='View offers', role_id=user_role.id),
            Permission(name='create_offer', description='Create offers', role_id=admin_role.id),
            Permission(name='edit_offer', description='Edit offers', role_id=admin_role.id),
            Permission(name='delete_offer', description='Delete offers', role_id=admin_role.id),
            Permission(name='redeem_offer', description='Redeem offers', role_id=user_role.id),
            Permission(name='manage_users', description='Manage users', role_id=admin_role.id),
        ]
        db.session.add_all(permissions)
        db.session.commit()
        
        # 3. Create Sample Users
        print("Creating sample users...")
        from werkzeug.security import generate_password_hash
        
        users = [
            User(
                email='customer@dewa.ae',
                username='ahmed_mansouri',
                password_hash=generate_password_hash('DewaCust@123'),
                first_name='Ahmed',
                last_name='Al Mansouri',
                phone='+971501234567'
            ),
            User(
                email='admin@dewa.ae',
                username='admin_dewa',
                password_hash=generate_password_hash('DewaAdmin@123'),
                first_name='Fatima',
                last_name='Al Mazrouei',
                phone='+971509876543'
            ),
            User(
                email='john.smith@dewa.ae',
                username='john_smith',
                password_hash=generate_password_hash('DewaCust@123'),
                first_name='John',
                last_name='Smith',
                phone='+971551234567'
            ),
        ]
        
        db.session.add_all(users)
        db.session.flush()
        
        # Assign roles
        users[0].roles.append(user_role)
        users[1].roles.append(admin_role)
        users[2].roles.append(user_role)
        
        db.session.commit()
        
        # 4. Create Categories
        print("Creating categories...")
        categories = [
            Category(category_name='Electricity Conservation', category_description='Save on electricity bills'),
            Category(category_name='Water Conservation', category_description='Reduce water consumption'),
            Category(category_name='Renewable Energy', category_description='Green energy solutions'),
            Category(category_name='Smart Metering', category_description='Smart meter technology'),
            Category(category_name='Home Services', category_description='Home efficiency services'),
        ]
        db.session.add_all(categories)
        db.session.commit()
        
        # 5. Create DEWA Partners
        print("Creating DEWA partners...")
        partners = [
            Partner(
                company_name='Al Fardan Exchange',
                business_type='Retail Partner',
                business_details='Leading exchange and retail partner offering DEWA bill payment services and energy-saving products'
            ),
            Partner(
                company_name='Emaar Properties',
                business_type='Real Estate',
                business_details='Major real estate developer providing smart homes with DEWA integration'
            ),
            Partner(
                company_name='Etisalat',
                business_type='Telecommunications',
                business_details='Telecom partner offering bundled services with DEWA utilities'
            ),
            Partner(
                company_name='First Abu Dhabi Bank',
                business_type='Financial Services',
                business_details='Banking partner providing installment plans for DEWA bills'
            ),
            Partner(
                company_name='Carrefour UAE',
                business_type='Retail',
                business_details='Hypermarket offering energy-efficient home appliances'
            ),
            Partner(
                company_name='Al Tayer Group',
                business_type='Automotive',
                business_details='Car dealer providing electric vehicle charging infrastructure'
            ),
        ]
        db.session.add_all(partners)
        db.session.commit()
        
        # 6. Add Partner Contacts
        print("Adding partner contacts...")
        partner_contacts = [
            PartnerContact(partner_id=partners[0].id, contact_name='Al Fardan - Phone', contact_phone='+971 4 XXX XXXX', contact_email='info@alfardan.ae'),
            PartnerContact(partner_id=partners[1].id, contact_name='Emaar - Main Office', contact_phone='+971 4 308 3888', contact_email='customerservice@emaar.ae'),
            PartnerContact(partner_id=partners[2].id, contact_name='Etisalat - Support', contact_phone='+971 4 XXX XXXX', contact_email='support@etisalat.ae'),
            PartnerContact(partner_id=partners[3].id, contact_name='FAB - Dubai', contact_phone='+971 4 XXX XXXX', contact_email='customer@fab.ae'),
            PartnerContact(partner_id=partners[4].id, contact_name='Carrefour - Support', contact_phone='+971 4 XXX XXXX', contact_email='info@carrefour.ae'),
            PartnerContact(partner_id=partners[5].id, contact_name='Al Tayer - Showroom', contact_phone='+971 4 XXX XXXX', contact_email='sales@altayer.ae'),
        ]
        db.session.add_all(partner_contacts)
        db.session.commit()
        
        # 7. Add Partner Locations
        print("Adding partner locations...")
        partner_locations = [
            PartnerLocation(partner_id=partners[0].id, location_name='Al Fardan Main', address='Al Fardan Exchange - Main Branch', city='Dubai', country='UAE'),
            PartnerLocation(partner_id=partners[1].id, location_name='Emaar Corporate', address='Emaar Corporate Office', city='Dubai', country='UAE'),
            PartnerLocation(partner_id=partners[2].id, location_name='Etisalat Dubai', address='Etisalat Head Office', city='Dubai', country='UAE'),
            PartnerLocation(partner_id=partners[3].id, location_name='FAB Dubai Branch', address='First Abu Dhabi Bank - Dubai Branch', city='Dubai', country='UAE'),
            PartnerLocation(partner_id=partners[4].id, location_name='Carrefour MOE', address='Carrefour Hypermarket - Mall of the Emirates', city='Dubai', country='UAE'),
            PartnerLocation(partner_id=partners[5].id, location_name='Al Tayer SZR', address='Al Tayer Showroom - Sheikh Zayed Road', city='Dubai', country='UAE'),
        ]
        db.session.add_all(partner_locations)
        db.session.commit()
        
        # 8. Create Sample Offers
        print("Creating sample offers...")
        now = datetime.utcnow()
        
        offers = [
            Offer(
                partner_id=partners[0].id,
                category_id=categories[0].id,
                offer_title='20% Discount on LED Lighting',
                offer_description='Get 20% off on all LED bulbs and smart lighting solutions. Perfect for reducing your electricity consumption.',
                discount_percentage=20,
                start_date=now,
                end_date=now + timedelta(days=60),
                offer_terms='Valid for all DEWA customers. Cannot be combined with other offers. Minimum purchase AED 100.'
            ),
            Offer(
                partner_id=partners[1].id,
                category_id=categories[1].id,
                offer_title='Free Water Auditing Service',
                offer_description='Get a professional water audit of your property completely free. Identify leaks and save water.',
                discount_percentage=0,
                start_date=now,
                end_date=now + timedelta(days=90),
                offer_terms='Available in Dubai area. Booking required. Valid till end of quarter.'
            ),
            Offer(
                partner_id=partners[2].id,
                category_id=categories[3].id,
                offer_title='50% Off Smart Meter Installation',
                offer_description='Install a smart meter and monitor your electricity usage in real-time. Save up to 50% on installation.',
                discount_percentage=50,
                start_date=now,
                end_date=now + timedelta(days=45),
                offer_terms='Includes one year maintenance. Professional installation included.'
            ),
            Offer(
                partner_id=partners[3].id,
                category_id=categories[2].id,
                offer_title='Solar Panel System 30% Discount',
                offer_description='Invest in renewable energy. Get 30% discount on solar panel systems and installation services.',
                discount_percentage=30,
                start_date=now,
                end_date=now + timedelta(days=120),
                offer_terms='Applicable on minimum purchase of AED 5000. Includes consultation and design.'
            ),
            Offer(
                partner_id=partners[4].id,
                category_id=categories[4].id,
                offer_title='Air Conditioning Maintenance - AED 99',
                offer_description='Keep your AC running efficiently. Professional cleaning and maintenance for just AED 99.',
                discount_percentage=0,
                start_date=now,
                end_date=now + timedelta(days=30),
                offer_terms='One unit per booking. Regular price AED 250. Booking required.'
            ),
            Offer(
                partner_id=partners[0].id,
                category_id=categories[0].id,
                offer_title='Get AED 50 Cashback on DEWA Bill Payment',
                offer_description='Pay your DEWA bill online and get AED 50 cashback. Minimum bill amount AED 500.',
                discount_percentage=0,
                start_date=now,
                end_date=now + timedelta(days=60),
                offer_terms='Valid once per customer per month. Cashback will be credited within 5 business days.'
            ),
            Offer(
                partner_id=partners[1].id,
                category_id=categories[4].id,
                offer_title='Smart Home Bundle - Save AED 1500',
                offer_description='Complete smart home automation package. Control lights, temperature, and water usage remotely.',
                discount_percentage=0,
                start_date=now,
                end_date=now + timedelta(days=90),
                offer_terms='Includes installation. Professional setup by certified technicians. 2-year warranty.'
            ),
            Offer(
                partner_id=partners[4].id,
                category_id=categories[1].id,
                offer_title='Water Filter System - 25% Off',
                offer_description='High-quality water filters for your home. Ensure clean drinking water while saving water.',
                discount_percentage=25,
                start_date=now,
                end_date=now + timedelta(days=45),
                offer_terms='Applicable on all water filter models. Includes installation and first replacement filter.'
            ),
            Offer(
                partner_id=partners[5].id,
                category_id=categories[2].id,
                offer_title='EV Charging Station Installation',
                offer_description='Install a home charging station for electric vehicles. Charge for just AED 0.50 per unit.',
                discount_percentage=0,
                start_date=now,
                end_date=now + timedelta(days=180),
                offer_terms='Available at selected locations. Free installation for apartments and villas.'
            ),
            Offer(
                partner_id=partners[3].id,
                category_id=categories[0].id,
                offer_title='Electricity Bill Installment Plans - 0% Interest',
                offer_description='Spread your DEWA bill payments over 3 months with zero interest charges.',
                discount_percentage=0,
                start_date=now,
                end_date=now + timedelta(days=365),
                offer_terms='Available for bills over AED 500. Approved customers only.'
            ),
        ]
        db.session.add_all(offers)
        db.session.commit()
        
        # 9. Create Sample Redemptions
        print("Creating sample redemptions...")
        redemptions = [
            OfferRedemption(
                user_id=users[0].id,
                offer_id=offers[0].id,
                status='approved'
            ),
            OfferRedemption(
                user_id=users[0].id,
                offer_id=offers[5].id,
                status='approved'
            ),
            OfferRedemption(
                user_id=users[2].id,
                offer_id=offers[2].id,
                status='pending'
            ),
        ]
        db.session.add_all(redemptions)
        db.session.commit()
        
        print("\n" + "="*50)
        print("✅ Database seeding completed successfully!")
        print("="*50)
        print("\n📊 Created:")
        print(f"  - {len(permissions)} Permissions")
        print(f"  - {len(roles := [user_role, admin_role])} Roles")
        print(f"  - {len(users)} Users")
        print(f"  - {len(categories)} Categories")
        print(f"  - {len(partners)} Partners")
        print(f"  - {len(partner_contacts)} Partner Contacts")
        print(f"  - {len(partner_locations)} Partner Locations")
        print(f"  - {len(offers)} Offers")
        print(f"  - {len(redemptions)} Sample Redemptions")
        
        print("\n👤 Test Accounts:")
        print("  1. Customer Account:")
        print("     Email: customer@dewa.ae")
        print("     Password: DewaCust@123")
        print("\n  2. Admin Account:")
        print("     Email: admin@dewa.ae")
        print("     Password: DewaAdmin@123")
        print("\n  3. Another Customer:")
        print("     Email: john.smith@dewa.ae")
        print("     Password: DewaCust@123")
        
        print("\n" + "="*50)

if __name__ == '__main__':
    seed_database()
