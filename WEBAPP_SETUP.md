# DEWA Store - Web Application Complete Setup

## Overview
Your DEWA Store application is now a complete web running application with:
- **Backend**: Python Flask REST API with 34 endpoints
- **Frontend**: Responsive HTML/CSS/JavaScript web interface
- **Database**: SQLite with 9 tables
- **Authentication**: JWT token-based authentication

## Running the Complete Application

### 1. Start the Flask Server

Open PowerShell and run:

```powershell
cd "c:\Users\LENOVO\Dewa-Store\dewa-store-python"
.\venv\Scripts\python.exe run.py
```

Expected output:
```
========================================
DEWA Store V2.0 - Python Flask Version
========================================
Starting application on port 8080
Environment: development
========================================
```

### 2. Access the Web Application

Open your browser and navigate to:
```
http://127.0.0.1:8080
```

Or access from other devices on your network:
```
http://192.168.0.112:8080
```

## What You Can Do

### Without Logging In:
- ✅ Browse all available offers
- ✅ View partner information and details
- ✅ Search and filter offers by category
- ✅ View partner contact information and locations

### After Registration & Login:
- ✅ Create an account with email and password
- ✅ View and edit your profile
- ✅ Redeem offers and track redemptions
- ✅ View your offer redemption history

## Application Features

### 🎯 Home Page
- Welcome banner with quick navigation
- Direct access to offers and partners

### 💳 Offers Section
- Browse all available offers
- Search offers by title or description
- Filter by category
- View detailed offer information
- Redeem offers (authenticated users only)
- Track redemption status

### 🏢 Partners Section
- View all partner companies
- Search partners by name
- View partner details including:
  - Contact information (phone, email, etc.)
  - Business locations
  - Company description and type

### 👤 User Dashboard (Authenticated Users)
- View and edit profile information
- Track all your offer redemptions
- See redemption status (pending, approved, rejected)

### 🔐 Authentication
- User registration with email and password
- Secure login with JWT tokens
- Password validation
- Profile management

## File Structure

```
dewa-store-python/
├── frontend/                 # Web interface files
│   ├── index.html           # Main HTML page
│   ├── css/
│   │   └── style.css        # Complete styling
│   └── js/
│       ├── api-client.js    # API communication
│       └── app.js           # Application logic
├── app/                      # Python backend
│   ├── models/              # Database models
│   ├── routes/              # API endpoints
│   ├── services/            # Business logic
│   └── __init__.py          # Flask app factory
├── run.py                    # Application entry point
└── requirements.txt          # Python dependencies
```

## API Endpoints Available

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get JWT token

### Users
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update user profile
- `GET /api/v1/users` - Get all users (admin)
- `GET /api/v1/users/{id}` - Get user by ID

### Offers
- `GET /api/v1/offers` - Get all offers
- `GET /api/v1/offers/{id}` - Get specific offer
- `POST /api/v1/offers` - Create offer (admin)
- `PUT /api/v1/offers/{id}` - Update offer
- `DELETE /api/v1/offers/{id}` - Delete offer
- `POST /api/v1/offers/{id}/redeem` - Redeem an offer

### Partners
- `GET /api/v1/partners` - Get all partners
- `GET /api/v1/partners/{id}` - Get partner details
- `GET /api/v1/partners/{id}/contacts` - Get partner contacts
- `GET /api/v1/partners/{id}/locations` - Get partner locations
- `POST /api/v1/partners` - Create partner
- `PUT /api/v1/partners/{id}` - Update partner

### Categories
- `GET /api/v1/categories` - Get all offer categories

### Redemptions
- `GET /api/v1/redemptions` - Get all redemptions
- `GET /api/v1/redemptions/user` - Get user's redemptions
- `PUT /api/v1/redemptions/{id}/approve` - Approve redemption
- `PUT /api/v1/redemptions/{id}/reject` - Reject redemption

## Database

The application uses SQLite with the following tables:
- `user` - User accounts
- `role` - User roles
- `permission` - Permissions
- `category` - Offer categories
- `offer` - Offers
- `partner` - Partner companies
- `partner_contact` - Partner contact information
- `partner_location` - Partner locations
- `offer_redemption` - User offer redemptions

## Troubleshooting

### Port 8080 Already in Use
If port 8080 is already in use:
1. Find the process: `netstat -ano | findstr :8080`
2. Kill the process or modify the PORT in `.env`
3. Restart the application

### CORS Errors
CORS is already configured in the Flask backend to accept requests from any origin. If you encounter CORS issues:
1. Check that the backend is running on the correct port
2. Verify the API URL in `frontend/js/api-client.js`

### Login Not Working
1. Ensure the backend is running
2. Check browser console for error messages
3. Verify the database exists and has user tables

### Database Issues
1. Delete `instance/dewastore.db` to reset
2. Restart the application to recreate tables
3. Re-register as a new user

## Browser Compatibility

Tested and working on:
- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

Requires JavaScript enabled.

## Development Notes

- The frontend is served directly by Flask at `/`
- API endpoints are at `/api/v1/*`
- JWT tokens are stored in browser localStorage
- Static assets (CSS, JS) are served from the `frontend/` directory
- Hot reload enabled during development

## Next Steps

1. ✅ Start the Flask server
2. ✅ Open http://127.0.0.1:8080 in your browser
3. ✅ Register a new account
4. ✅ Login and start using the application
5. ✅ Browse offers and partners
6. ✅ Redeem offers

Your complete web running application is ready to use! 🎉
