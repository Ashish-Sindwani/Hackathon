# DEWA Store V2.0 - Python Flask Version

A complete rewrite of the DEWA Store platform using Python Flask instead of Java Spring Boot.

## Features

- **RESTful API** - Complete REST API endpoints for offers, partners, users, and authentication
- **Database Models** - SQLAlchemy ORM models for all entities
- **User Authentication** - JWT-based authentication with access and refresh tokens
- **Offer Management** - Create, read, update, delete offers with advanced search
- **Partner Management** - Manage partners, their contacts, and locations
- **User Management** - User registration, profile management, and role-based access
- **Database Support** - SQL Server, SQLite (default for development)
- **CORS Support** - Cross-origin requests enabled
- **Logging** - Comprehensive application logging

## Project Structure

```
dewa-store-python/
├── app/
│   ├── __init__.py           # Application factory
│   ├── models/               # SQLAlchemy models
│   │   └── __init__.py      # All database models
│   ├── services/             # Business logic layer
│   │   ├── offer_service.py
│   │   ├── partner_service.py
│   │   ├── user_service.py
│   │   ├── auth_service.py
│   │   └── __init__.py
│   ├── routes/               # API endpoints
│   │   ├── offer_bp.py      # Offer endpoints
│   │   ├── partner_bp.py    # Partner endpoints
│   │   ├── user_bp.py       # User endpoints
│   │   ├── auth_bp.py       # Authentication endpoints
│   │   └── __init__.py
│   └── config/               # Configuration
│       └── __init__.py
├── migrations/               # Database migrations (Alembic)
├── logs/                     # Application logs
├── run.py                    # Application entry point
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables
└── README.md                # This file
```

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- (Optional) SQL Server for production
- (Optional) Redis for caching

## Installation

### 1. Clone/Extract the project
```bash
cd dewa-store-python
```

### 2. Create a virtual environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Edit `.env` file with your configuration:
```properties
FLASK_ENV=development
SQLALCHEMY_DATABASE_URI=sqlite:///dewastore.db
REDIS_HOST=localhost
REDIS_PORT=6379
```

### 5. Initialize database
```bash
# The database tables will be created automatically on first run
# Or manually create them:
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
```

## Running the Application

### Development Mode
```bash
python run.py
```

The application will start on `http://localhost:8080`

### Production Mode
```bash
export FLASK_ENV=production
gunicorn -w 4 -b 0.0.0.0:8080 run:app
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/refresh` - Refresh access token
- `GET /api/v1/auth/check-email` - Check email availability
- `GET /api/v1/auth/check-username` - Check username availability

### Offers
- `GET /api/v1/offers` - Get all offers (paginated)
- `GET /api/v1/offers/{id}` - Get offer details
- `GET /api/v1/offers/category/{categoryId}` - Get offers by category
- `GET /api/v1/offers/partner/{partnerId}` - Get offers by partner
- `GET /api/v1/offers/search` - Search offers
- `POST /api/v1/offers` - Create offer (requires auth)
- `PUT /api/v1/offers/{id}` - Update offer (requires auth)
- `DELETE /api/v1/offers/{id}` - Delete offer (requires auth)
- `PATCH /api/v1/offers/{id}/status` - Change offer status (requires auth)

### Partners
- `GET /api/v1/partners` - Get all partners (paginated)
- `GET /api/v1/partners/{id}` - Get partner details
- `GET /api/v1/partners/active` - Get active partners
- `GET /api/v1/partners/search` - Search partners
- `POST /api/v1/partners` - Create partner (requires auth)
- `PUT /api/v1/partners/{id}` - Update partner (requires auth)
- `DELETE /api/v1/partners/{id}` - Delete partner (requires auth)
- `POST /api/v1/partners/{id}/approve` - Approve partner (requires auth)
- `POST /api/v1/partners/{id}/reject` - Reject partner (requires auth)
- `GET /api/v1/partners/{id}/contacts` - Get partner contacts
- `POST /api/v1/partners/{id}/contacts` - Add contact (requires auth)
- `GET /api/v1/partners/{id}/locations` - Get partner locations
- `POST /api/v1/partners/{id}/locations` - Add location (requires auth)

### Users
- `GET /api/v1/users` - Get all users (requires auth)
- `GET /api/v1/users/{id}` - Get user details (requires auth)
- `GET /api/v1/users/profile` - Get current user profile (requires auth)
- `PUT /api/v1/users/{id}` - Update user (requires auth)
- `POST /api/v1/users/{id}/change-password` - Change password (requires auth)
- `POST /api/v1/users/{id}/deactivate` - Deactivate account (requires auth)
- `GET /api/v1/users/search` - Search users (requires auth)
- `GET /api/v1/users/{id}/redemptions` - Get user redemptions (requires auth)

## Example API Requests

### Register User
```bash
curl -X POST http://localhost:8080/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "securepassword123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Login
```bash
curl -X POST http://localhost:8080/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username_or_email": "john@example.com",
    "password": "securepassword123"
  }'
```

### Get All Offers
```bash
curl http://localhost:8080/api/v1/offers?page=0&size=20
```

### Create Offer (requires token)
```bash
curl -X POST http://localhost:8080/api/v1/offers \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "partner_id": 1,
    "category_id": 1,
    "offer_title": "Summer Discount",
    "offer_description": "50% off on selected items",
    "discount_percentage": 50,
    "offer_type": "DISCOUNT"
  }'
```

## Database Schema

The application uses the following main entities:

- **User** - User accounts and authentication
- **Role** - User roles for authorization
- **Permission** - Fine-grained permissions
- **Partner** - Partner companies offering deals
- **PartnerContact** - Contact information for partners
- **PartnerLocation** - Physical locations of partners
- **Category** - Product/service categories
- **Offer** - Promotional offers from partners
- **OfferRedemption** - Tracking of offer usage

## Configuration

All configuration is managed through environment variables in the `.env` file:

```properties
# Flask Settings
FLASK_ENV=development
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key

# Database
SQLALCHEMY_DATABASE_URI=sqlite:///dewastore.db

# Server
SERVER_PORT=8080

# Redis (optional)
REDIS_HOST=localhost
REDIS_PORT=6379

# JWT
JWT_EXPIRATION_HOURS=24
JWT_REFRESH_EXPIRATION_DAYS=7

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:4200
```

## Database Migrations

To create and apply database migrations:

```bash
# Initialize migration folder (one-time)
flask db init

# Create a new migration
flask db migrate -m "Add new column"

# Apply migrations
flask db upgrade

# Rollback migration
flask db downgrade
```

## Development

### Running Tests
```bash
pytest
```

### Code Style
```bash
# Format code with black
black app/

# Lint with flake8
flake8 app/
```

## Deployment

### Using Docker
```bash
docker build -t dewa-store-python .
docker run -p 8080:8080 dewa-store-python
```

### Using Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:8080 run:app
```

## Troubleshooting

### Database Connection Error
- Ensure your database is running
- Check SQLALCHEMY_DATABASE_URI in .env
- Verify database credentials

### Import Errors
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again
- Check Python version is 3.8+

### Port Already in Use
- Change SERVER_PORT in .env
- Or kill the process using the port

## License

DEWA Store V2.0 - Python Flask Edition

## Support

For issues or questions, please refer to the documentation or contact the development team.
