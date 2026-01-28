# 🚀 DEWA Store - Quick Start (30 Seconds)

## Start the Application

```powershell
cd "c:\Users\LENOVO\Dewa-Store\dewa-store-python"
.\venv\Scripts\python.exe run.py
```

## Open in Browser

```
http://127.0.0.1:8080
```

## Done! 🎉

Your application is running. Now you can:
- ✅ Register a new account
- ✅ Browse offers
- ✅ View partners
- ✅ Redeem offers
- ✅ Manage your profile

---

## Features at a Glance

| Feature | How to Use |
|---------|-----------|
| **Register** | Click "Register" button, fill form, submit |
| **Login** | Click "Login" button, enter credentials |
| **Browse Offers** | Click "Offers" in navigation, search/filter |
| **View Partners** | Click "Partners", search by name |
| **Redeem Offer** | Login → Click "Redeem" on any offer |
| **Dashboard** | Login → Click "Dashboard" to see profile & redemptions |

---

## Technology Stack

- **Frontend**: HTML5 + CSS3 + JavaScript
- **Backend**: Python Flask
- **Database**: SQLite
- **Auth**: JWT Tokens

---

## API Access

All 34 REST endpoints available at `http://127.0.0.1:8080/api/v1/*`

Example:
```bash
curl http://127.0.0.1:8080/api/v1/offers
```

---

## Troubleshooting

**Port 8080 in use?**
- Kill process: `taskkill /F /IM python.exe`
- Or change port in `.env` file

**Database error?**
- Delete `instance/dewastore.db`
- Restart the app

**UI not loading?**
- Hard refresh: `Ctrl + Shift + R`
- Check browser console: `F12`

---

## Need Help?

Read these files:
- **WEB_APP_GUIDE.md** - Complete guide
- **WEBAPP_SETUP.md** - Setup & troubleshooting
- **DEPLOYMENT_COMPLETE.md** - Full summary

---

## Files Overview

```
dewa-store-python/
├── frontend/          # Web interface (HTML/CSS/JS)
├── app/              # Python backend
├── instance/         # Database (SQLite)
└── run.py            # Start here!
```

---

**That's it! Start using your application now.** 🚀
