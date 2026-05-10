# Quick Start Guide - College Portal

## Prerequisites Checklist

### Required Software
- [ ] **Python 3.9+** - Download from https://www.python.org/downloads/
  - **Important**: During installation, check "Add Python to PATH"
- [ ] **Node.js 16+** - Download from https://nodejs.org/
  - **Important**: During installation, check "Add to PATH"
- [ ] **MySQL 8.0+** - Download from https://dev.mysql.com/downloads/mysql/
  - **Important**: Remember your root password
- [ ] **Git** - Download from https://git-scm.com/

## Quick Start (Windows PowerShell)

### 1. Install Prerequisites
Download and install all required software above. Make sure to:
- Add Python to PATH
- Add Node.js to PATH
- Start MySQL service

### 2. Verify Installations
Open PowerShell and run:
```powershell
python --version        # Should show Python 3.9+
node --version         # Should show Node 16+
npm --version          # Should show npm version
mysql --version        # Should show MySQL version
```

### 3. Setup Backend

Navigate to the backend folder and run the setup script:

**Option A: Using PowerShell script (Recommended)**
```powershell
cd c:\Users\yamini\project\college_portal
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\setup_backend.ps1
```

**Option B: Manual setup**
```powershell
cd c:\Users\yamini\project\college_portal
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
```

### 4. Setup Frontend

Navigate to the frontend folder and run:

```powershell
cd c:\Users\yamini\project\frontend
.\setup_frontend.ps1
```

Or manually:
```powershell
cd c:\Users\yamini\project\frontend
npm install
```

### 5. Create MySQL Database

Open MySQL command line:
```bash
mysql -u root -p
```

Enter your password, then run:
```sql
CREATE DATABASE college_portal CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'college_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON college_portal.* TO 'college_user'@'localhost';
FLUSH PRIVILEGES;
exit
```

### 6. Configure Environment

In `c:\Users\yamini\project\college_portal`, copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example -Destination .env
```

Edit `.env` with your values:
```
DB_NAME=college_portal
DB_USER=college_user
DB_PASSWORD=secure_password
DB_HOST=localhost
DB_PORT=3306
SECRET_KEY=your-secret-key-here
JWT_SECRET=your-jwt-secret-key
```

### 7. Run Servers

**Terminal 1 - Backend:**
```powershell
cd c:\Users\yamini\project\college_portal
.\venv\Scripts\Activate.ps1
python manage.py runserver
```

**Terminal 2 - Frontend:**
```powershell
cd c:\Users\yamini\project\frontend
npm start
```

## URLs After Setup

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api
- **Swagger Docs**: http://localhost:8000/api/docs/
- **Admin Panel**: http://localhost:8000/admin/

## Testing with Postman

1. Open Postman
2. Click "Import"
3. Select `C:\Users\yamini\project\College_Portal_API.postman_collection.json`
4. Start testing API endpoints

## Troubleshooting

### Python not found
- Make sure Python is installed with "Add to PATH" enabled
- Restart your terminal/PowerShell
- Try the full path: `C:\Python311\python.exe --version` (adjust version)

### Module not found errors
- Activate venv first: `.\venv\Scripts\Activate.ps1`
- Reinstall requirements: `pip install -r requirements.txt`

### MySQL connection error
- Start MySQL service: `mysql.server start` (Mac) or use MySQL Workbench
- Verify credentials in `.env` file
- Check MySQL is running: `mysql -u root -p`

### Port already in use
- Backend uses 8000, Frontend uses 3000
- If ports are in use, check for other processes or use different ports:
  - Backend: `python manage.py runserver 8001`
  - Frontend: `PORT=3001 npm start`

### npm install fails
- Delete `node_modules` and `package-lock.json`
- Run `npm install` again
- Make sure Node.js is properly installed

## Next Steps

1. **Register a student account** via the web app
2. **Login** to get JWT token
3. **Test endpoints** in Postman using the token
4. **Explore the admin panel** at http://localhost:8000/admin/

## Support

For more detailed information, see:
- `/college_portal/README.md` - Backend documentation
- `/SETUP.md` - Complete setup guide
- `College_Portal_API.postman_collection.json` - API examples

---

**Happy Coding!** 🚀
