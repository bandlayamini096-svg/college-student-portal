# College Portal Full-Stack Project

This repository contains both the backend and frontend for your college portal project.

## Project layout

- `college_portal/` — Django backend
- `frontend/` — React frontend
- `College_Portal_API.postman_collection.json` — Postman API collection
- `setup_all.bat` — Windows batch script to install backend and frontend dependencies together
- `QUICKSTART.md` — quick start instructions
- `SETUP.md` — complete setup guide

## How to build and run both

### Option 1: Use the root setup script (Windows)

Open PowerShell in `c:\Users\yamini\project` and run:

```powershell
.\setup_all.bat
```

> Note: The root install script is named `setup_all.bat`.

It will:
- create a Python virtual environment in `college_portal/venv`
- install backend Python dependencies
- install frontend npm dependencies

### Option 2: Manual backend + frontend setup

#### Backend

```powershell
cd c:\Users\yamini\project\college_portal
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
```

Then run the backend:

```powershell
python manage.py runserver
```

#### Recommended shortcut script

If Python or Node are not on your PATH, use the project helper script:

```powershell
cd c:\Users\yamini\project
.\run_project.bat
```

This starts backend and frontend in separate windows using explicit paths.

Backend URL:

- http://localhost:8000
- API prefix: http://localhost:8000/api
- Admin: http://localhost:8000/admin/

#### Frontend

```powershell
cd c:\Users\yamini\project\frontend
npm install
npm start
```

Frontend URL:

- http://localhost:3000

### Build frontend for production

```powershell
cd c:\Users\yamini\project\frontend
npm run build
```

The production build output will be in `frontend/build/`.

## Database details

### Current repo config

The backend currently uses SQLite by default in `college_portal/db.sqlite3`.

### If you want MySQL instead

Uncomment and configure the MySQL block in `college_portal/config/settings.py` and set your environment variables in `college_portal/.env`.

Example `.env` values:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=college_portal
DB_USER=college_user
DB_PASSWORD=secure_password
DB_HOST=localhost
DB_PORT=3306
JWT_SECRET=your-jwt-secret
```

## API testing

Open Postman and import:

`c:\Users\yamini\project\College_Portal_API.postman_collection.json`

## Recommended workflow

1. Start backend in one terminal:
   - `cd college_portal`
   - `venv\Scripts\Activate.ps1`
   - `python manage.py runserver`
2. Start frontend in another terminal:
   - `cd frontend`
   - `npm start`
3. Open the app at `http://localhost:3000`
4. Use Postman to test API endpoints from the imported collection

## Notes

- If Node or Python is not found, confirm they are installed and on PATH.
- The frontend and backend live inside the same repo but run as separate dev servers.
- If you want a single full-stack deployment later, you can build `frontend` and serve the files from Django.
