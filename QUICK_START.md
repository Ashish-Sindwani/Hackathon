# DEWA Store V2.0 - Python Flask Quick Start Guide

## What is This?

This is a complete Python/Flask rewrite of the DEWA Store application. The original Java Spring Boot application has been rewritten using:

- **Flask** - Python web framework
- **SQLAlchemy** - ORM for database operations
- **Flask-JWT-Extended** - JWT authentication
- **Flask-CORS** - Cross-origin support
- **SQLite** - Default database (can be changed to SQL Server)

## Quick Start (5 minutes)

### Option 1: Windows Batch Script
Simply double-click `startup.bat` and the application will:
1. Create a virtual environment
2. Install all dependencies
3. Start the Flask server on `http://localhost:8080`

### Option 2: Linux/macOS Shell Script
```bash
chmod +x startup.sh
./startup.sh
```

### Option 3: Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python run.py
```

## Accessing the Application

Once running, the API will be available at: `http://localhost:8080`

### Health Check
```bash
curl http://localhost:8080/health
```

### Test User Registration
```bash
curl -X POST http://localhost:8080/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "TestPassword123",
    "first_name": "Test",
    "last_name": "User"
  }'
```

### Test Login
```bash
curl -X POST http://localhost:8080/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username_or_email": "test@example.com",
    "password": "TestPassword123"
  }'
```

## Key Differences from Java Version

| Feature | Java Spring | Python Flask |
|---------|-------------|--------------|
| Framework | Spring Boot 2.7 | Flask 3.0 |
| ORM | Spring Data JPA | SQLAlchemy |
| Database | SQL Server/Oracle/MongoDB | SQLite (default), SQL Server |
| Authentication | Spring Security + JWT | Flask-JWT-Extended |
| API Documentation | Swagger | Manual |
| Package Manager | Maven | pip |
| Deployment | War file / Docker | Python script / Gunicorn |

## Configuration

Edit the `.env` file to configure:

```properties
# Change these for production
FLASK_ENV=development
SECRET_KEY=change-me-in-production
JWT_SECRET_KEY=change-me-in-production

# Change database
SQLALCHEMY_DATABASE_URI=sqlite:///dewastore.db

# Server port
SERVER_PORT=8080

# CORS origins
CORS_ORIGINS=http://localhost:3000,http://localhost:4200
```

## Database

By default, the application uses SQLite (`dewastore.db`). To use SQL Server:

1. Install SQL Server (or use an existing instance)
2. Update `.env`:
```properties
SQLALCHEMY_DATABASE_URI=mssql+pyodbc://sa:YourPassword@localhost/dewastore?driver=ODBC+Driver+17+for+SQL+Server
```

3. Restart the application

## Project Structure

```
dewa-store-python/
├── app/
│   ├── models/        # Database models
│   ├── services/      # Business logic
│   ├── routes/        # API endpoints
│   └── config/        # Configuration
├── run.py            # Entry point
├── startup.bat       # Windows startup
├── startup.sh        # Linux/macOS startup
├── requirements.txt  # Dependencies
├── .env              # Configuration
└── README.md         # Full documentation
```

## Stopping the Application

Press `Ctrl+C` in the terminal where the application is running.

## Troubleshooting

### Port 8080 already in use
Change `SERVER_PORT` in `.env` to an available port (e.g., 8081)

### Module not found errors
Make sure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

### Database locked (SQLite)
Delete `dewastore.db` and restart the application

### SQL Server connection error
- Ensure SQL Server is running
- Verify credentials in `.env`
- Check the ODBC driver is installed

## Development Tips

### View logs
```bash
tail -f logs/application.log
```

## Next Steps

1. ✅ Application is running
2. 📝 Create test user through `/api/v1/auth/register`
3. 🔐 Login to get JWT token via `/api/v1/auth/login`
4. 📚 Explore API endpoints (see README.md for full list)
5. 🔧 Customize configuration in `.env`
6. 💾 Change database if needed

## Support & Documentation

See `README.md` for complete API documentation, database schema, and deployment guides.

---

**DEWA Store V2.0 - Python Flask Edition**
