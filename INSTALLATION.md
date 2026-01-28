# DEWA Store V2.0 - Python Flask Installation Guide

## ✅ What Has Been Created

A complete Python Flask rewrite of the DEWA Store platform with:

✅ **9 Database Models** (User, Role, Partner, Offer, Category, etc.)
✅ **34 REST API Endpoints** (Auth, Offers, Partners, Users)
✅ **Service Layer** (Business logic separated from routes)
✅ **JWT Authentication** (Secure token-based auth)
✅ **Database Configuration** (SQLite by default, supports SQL Server)
✅ **CORS Support** (Cross-origin requests enabled)
✅ **Comprehensive Logging** (File and console logging)
✅ **Docker Support** (Dockerfile and docker-compose.yml)
✅ **Easy Startup Scripts** (Windows .bat and Linux/macOS .sh)

## 📁 Project Location

```
c:\Users\LENOVO\Dewa-Store\dewa-store-python\
```

## 🚀 Quick Start (Choose One)

### Option 1: Windows Users (Easiest)
1. Open File Explorer
2. Navigate to `C:\Users\LENOVO\Dewa-Store\dewa-store-python\`
3. **Double-click** `startup.bat`
4. Wait for "Starting DEWA Store V2.0 - Python Flask" message
5. Open browser: `http://localhost:8080`

### Option 2: PowerShell / Command Prompt
```powershell
cd C:\Users\LENOVO\Dewa-Store\dewa-store-python
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

### Option 3: Linux/macOS
```bash
cd ~/Dewa-Store/dewa-store-python
chmod +x startup.sh
./startup.sh
```

## 📊 What Works Out of the Box

### ✅ Authentication
- User Registration: `/api/v1/auth/register`
- User Login: `/api/v1/auth/login`
- Token Refresh: `/api/v1/auth/refresh`
- Email/Username Check: `/api/v1/auth/check-email`, `/api/v1/auth/check-username`

### ✅ Offers Management
- List Offers: `GET /api/v1/offers`
- Get Offer: `GET /api/v1/offers/{id}`
- Search Offers: `GET /api/v1/offers/search?q=term`
- Create Offer: `POST /api/v1/offers` (requires auth)
- Update Offer: `PUT /api/v1/offers/{id}` (requires auth)
- Delete Offer: `DELETE /api/v1/offers/{id}` (requires auth)

### ✅ Partners Management
- List Partners: `GET /api/v1/partners`
- Get Partner: `GET /api/v1/partners/{id}`
- Search Partners: `GET /api/v1/partners/search?q=term`
- Manage Contacts: `/api/v1/partners/{id}/contacts`
- Manage Locations: `/api/v1/partners/{id}/locations`
- Approve/Reject Partners: `/api/v1/partners/{id}/approve|reject`

### ✅ Users Management
- List Users: `GET /api/v1/users` (requires auth)
- Get User: `GET /api/v1/users/{id}` (requires auth)
- Update Profile: `PUT /api/v1/users/{id}` (requires auth)
- Change Password: `POST /api/v1/users/{id}/change-password`
- View Redemptions: `GET /api/v1/users/{id}/redemptions`

## 🧪 Test the API

### 1. Register a User
```bash
curl -X POST http://localhost:8080/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePassword123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

**Response:**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "is_active": true,
    "email_verified": false,
    "created_at": "2026-01-27T18:30:00",
    "roles": []
  }
}
```

### 2. Login to Get Token
```bash
curl -X POST http://localhost:8080/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username_or_email": "john@example.com",
    "password": "SecurePassword123"
  }'
```

**Response:**
```json
{
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": { ... }
}
```

### 3. Use Token in Requests
```bash
curl http://localhost:8080/api/v1/users \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Get Offers (No Auth Required)
```bash
curl http://localhost:8080/api/v1/offers?page=0&size=10
```

## 📝 Configuration

### Default Settings (.env)
```properties
# Server
FLASK_ENV=development
SERVER_PORT=8080

# Security
SECRET_KEY=your-secret-key-change-in-production
JWT_SECRET_KEY=your-jwt-secret-key-change-in-production

# Database (SQLite by default)
SQLALCHEMY_DATABASE_URI=sqlite:///dewastore.db

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:4200
```

### Change to SQL Server
Edit `.env`:
```properties
SQLALCHEMY_DATABASE_URI=mssql+pyodbc://sa:YourPassword123@localhost/dewastore?driver=ODBC+Driver+17+for+SQL+Server
```

Restart the application.

## 🗂️ Project Structure

```
dewa-store-python/
├── app/
│   ├── __init__.py                 # Application factory
│   ├── models/
│   │   └── __init__.py             # 9 Database models
│   ├── services/
│   │   ├── offer_service.py        # Offer business logic
│   │   ├── partner_service.py      # Partner business logic
│   │   ├── user_service.py         # User business logic
│   │   ├── auth_service.py         # Auth business logic
│   │   └── __init__.py
│   ├── routes/
│   │   ├── auth_bp.py              # 7 Auth endpoints
│   │   ├── offer_bp.py             # 9 Offer endpoints
│   │   ├── partner_bp.py           # 11 Partner endpoints
│   │   ├── user_bp.py              # 7 User endpoints
│   │   └── __init__.py
│   └── config/
│       └── __init__.py             # Configuration
├── logs/                           # Application logs
├── migrations/                     # Database migrations (Alembic)
├── run.py                         # Application entry point
├── startup.bat                    # Windows startup script
├── startup.sh                     # Linux/macOS startup script
├── requirements.txt               # Python dependencies
├── .env                           # Configuration file
├── Dockerfile                     # Docker image
├── docker-compose.yml             # Docker Compose
├── README.md                      # Full documentation
├── QUICK_START.md                 # Quick start guide
├── VERSION_COMPARISON.md          # Java vs Python comparison
└── INSTALLATION.md                # This file
```

## 🐛 Troubleshooting

### Issue: "Python is not installed"
**Solution:** Download Python from https://www.python.org/downloads/ (3.8+)

### Issue: "Port 8080 already in use"
**Solution:** Change `SERVER_PORT` in `.env` to another port (e.g., 8081)

### Issue: "Module not found" errors
**Solution:** Make sure virtual environment is activated:
```bash
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/macOS
```

Then install dependencies:
```bash
pip install -r requirements.txt
```

### Issue: Database connection fails
**Solution:** 
- SQLite: Ensure write permissions in the project directory
- SQL Server: Check connection string in `.env` and verify SQL Server is running

### Issue: "Permission denied" on startup.sh
**Solution:**
```bash
chmod +x startup.sh
./startup.sh
```

## 📚 API Documentation

See [README.md](README.md) for complete API documentation with:
- All 34 endpoints
- Request/response examples
- Error codes
- Pagination details

## 🔐 Security Notes

For **production deployment**, change these in `.env`:
```properties
FLASK_ENV=production
SECRET_KEY=generate-a-strong-random-key
JWT_SECRET_KEY=generate-a-strong-random-key
```

## 🚀 Production Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8080 run:app
```

### Using Docker
```bash
docker build -t dewa-store-python .
docker run -p 8080:8080 dewa-store-python
```

### Using Docker Compose
```bash
docker-compose up -d
```

## 📞 Support

1. Check [README.md](README.md) for full API documentation
2. See [QUICK_START.md](QUICK_START.md) for quick examples
3. Review [VERSION_COMPARISON.md](VERSION_COMPARISON.md) for Java vs Python comparison

## ✨ Next Steps

1. ✅ Start the application (use one of the startup options above)
2. 📝 Register a user via `/api/v1/auth/register`
3. 🔐 Login to get JWT token via `/api/v1/auth/login`
4. 📚 Explore API endpoints
5. 🔧 Customize configuration in `.env`
6. 📊 Create offers and partners through the API

---

**Installation Complete! The Python Flask version is ready to use.**

**Application URL:** `http://localhost:8080`
**API Health Check:** `http://localhost:8080/health`
