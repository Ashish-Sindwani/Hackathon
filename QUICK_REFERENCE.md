# 🚀 DEWA Store Python Flask - Quick Reference

## 📍 Location
```
c:\Users\LENOVO\Dewa-Store\dewa-store-python\
```

## ⚡ Start Application (3 Options)

### Option 1: Windows (Easiest)
Double-click: `startup.bat`

### Option 2: Command Line (Any OS)
```bash
cd c:\Users\LENOVO\Dewa-Store\dewa-store-python
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

## 🌐 Access Application
- **Main URL**: `http://localhost:8080`
- **Health Check**: `http://localhost:8080/health`

## 🔐 Authentication

### Register
```bash
curl -X POST http://localhost:8080/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePass123",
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
    "password": "SecurePass123"
  }'
```

Save the `access_token` from response.

## 📚 Main API Endpoints

### Offers (No Auth Required)
```
GET    /api/v1/offers                      - List all offers
GET    /api/v1/offers/{id}                 - Get offer details
GET    /api/v1/offers/search?q=term        - Search offers
GET    /api/v1/offers/category/{catId}    - Offers by category
GET    /api/v1/offers/partner/{partId}    - Offers by partner
```

### Offers (Auth Required)
```
POST   /api/v1/offers                      - Create offer
PUT    /api/v1/offers/{id}                 - Update offer
DELETE /api/v1/offers/{id}                 - Delete offer
PATCH  /api/v1/offers/{id}/status          - Change status
```

### Partners (No Auth Required)
```
GET    /api/v1/partners                    - List all partners
GET    /api/v1/partners/{id}               - Get partner details
GET    /api/v1/partners/active             - Active partners only
GET    /api/v1/partners/search?q=term      - Search partners
```

### Partners (Auth Required)
```
POST   /api/v1/partners                    - Create partner
PUT    /api/v1/partners/{id}               - Update partner
DELETE /api/v1/partners/{id}               - Delete partner
POST   /api/v1/partners/{id}/approve       - Approve partner
POST   /api/v1/partners/{id}/reject        - Reject partner
GET    /api/v1/partners/{id}/contacts      - Partner contacts
POST   /api/v1/partners/{id}/contacts      - Add contact
GET    /api/v1/partners/{id}/locations     - Partner locations
POST   /api/v1/partners/{id}/locations     - Add location
```

### Users (Auth Required)
```
GET    /api/v1/users                       - List all users
GET    /api/v1/users/{id}                  - Get user details
GET    /api/v1/users/profile               - Current user profile
PUT    /api/v1/users/{id}                  - Update profile
POST   /api/v1/users/{id}/change-password  - Change password
POST   /api/v1/users/{id}/deactivate       - Deactivate account
GET    /api/v1/users/{id}/redemptions      - User's offer redemptions
```

### Auth
```
POST   /api/v1/auth/register               - Register user
POST   /api/v1/auth/login                  - Login user
POST   /api/v1/auth/refresh                - Refresh token
GET    /api/v1/auth/check-email?email=...  - Check email available
GET    /api/v1/auth/check-username?username=...  - Check username
```

## 🔑 Using Authorization

Use the token in the `Authorization` header:
```bash
curl -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  http://localhost:8080/api/v1/users
```

## 📄 Configuration (.env)

```properties
FLASK_ENV=development              # Change to 'production' for live
SERVER_PORT=8080                   # Port number
SECRET_KEY=your-secret-key         # Change in production!
JWT_SECRET_KEY=jwt-secret-key      # Change in production!
SQLALCHEMY_DATABASE_URI=sqlite:///dewastore.db
CORS_ORIGINS=http://localhost:3000
```

## 🗄️ Database

- **Default**: SQLite (creates `dewastore.db`)
- **Alternative**: SQL Server (update `.env` SQLALCHEMY_DATABASE_URI)

## 📦 Project Structure
```
app/
├── models/          - 9 database entities
├── services/        - Business logic (auth, user, offer, partner)
├── routes/          - API endpoints (auth, user, offer, partner)
└── config/          - Configuration management

run.py              - Start here!
requirements.txt    - Dependencies
.env                - Configuration
```

## 🛑 Stop Application
Press `Ctrl+C` in terminal

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| Port 8080 in use | Change `SERVER_PORT` in `.env` |
| Module not found | Run `pip install -r requirements.txt` |
| Python not found | Install Python 3.8+ from python.org |
| Database error | Delete `dewastore.db` and restart |
| Permission denied | Run `chmod +x startup.sh` |

## 📚 Documentation Files

- `README.md` - Complete API documentation
- `QUICK_START.md` - 5-minute setup guide
- `INSTALLATION.md` - Detailed installation
- `VERSION_COMPARISON.md` - Java vs Python comparison
- `COMPLETION_SUMMARY.md` - Project summary
- `FILE_MANIFEST.md` - All files list

## 💾 Production Deployment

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

## 🔄 Key Differences from Java Version

| Feature | Java | Python |
|---------|------|--------|
| Framework | Spring Boot | Flask |
| Setup Time | 10 min | 2 min |
| Memory | 400-500MB | 50-100MB |
| Deployment | JAR/WAR | Python script |

## ✅ What's Included

✅ 9 Database models
✅ 50+ service methods
✅ 34 REST API endpoints
✅ JWT authentication
✅ User management
✅ Offer management
✅ Partner management
✅ Docker support
✅ Complete documentation

## 🎯 Quick Test

```bash
# Check health
curl http://localhost:8080/health

# Register user
curl -X POST http://localhost:8080/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@test.com","password":"Test123"}'

# Get offers
curl http://localhost:8080/api/v1/offers
```

---

**DEWA Store V2.0 - Python Flask Edition**
Ready to Use ✅
