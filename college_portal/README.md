# College Portal - README

## Project Overview
A complete college management portal built with Django REST Framework and MySQL.

## Tech Stack
- **Backend**: Django 4.2 + Django REST Framework
- **Database**: MySQL
- **Authentication**: JWT (JSON Web Tokens)
- **API Documentation**: Swagger/OpenAPI (DRF Spectacular)

## Project Structure
```
college_portal/
├── config/              # Django configuration
├── core/               # Main app
│   ├── models.py       # Database models
│   ├── serializers.py  # API serializers (DTOs)
│   ├── views.py        # API views
│   ├── authentication.py # JWT authentication
│   └── urls/           # URL routing
├── manage.py
├── requirements.txt
└── .env.example
```

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# or
source venv/bin/activate      # Mac/Linux
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Setup

#### Create MySQL Database
```sql
CREATE DATABASE college_portal CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'college_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON college_portal.* TO 'college_user'@'localhost';
FLUSH PRIVILEGES;
```

#### Configure Environment Variables
Copy `.env.example` to `.env` and update:
```
DB_NAME=college_portal
DB_USER=college_user
DB_PASSWORD=secure_password
DB_HOST=localhost
DB_PORT=3306
SECRET_KEY=your-secret-key-here
JWT_SECRET=your-jwt-secret-key
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (for admin panel)
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

The server will run at `http://localhost:8000`

## API Endpoints

### Authentication
- `POST /api/auth/student/register` - Register new student
- `POST /api/auth/student/login` - Student login
- `POST /api/auth/faculty/register` - Register new faculty
- `POST /api/auth/faculty/login` - Faculty login
- `POST /api/auth/admin/register` - Register new admin
- `POST /api/auth/admin/login` - Admin login
- `POST /api/auth/forgot-password` - Send password reset email
- `POST /api/auth/reset-password` - Reset password with token
- `POST /api/auth/change-password` - Change password (authenticated)

### API Documentation
- Swagger UI: `http://localhost:8000/api/docs/`
- OpenAPI Schema: `http://localhost:8000/api/schema/`

## Admin Panel
- URL: `http://localhost:8000/admin/`
- Login with superuser credentials

## Week 1 Deliverables
✅ Project structure created
✅ Database schema implemented
✅ Models created (STUDENT, FACULTY, ADMIN)
✅ DTOs/Serializers created
✅ DRF and Swagger configured

## Next Steps (Week 2)
- Complete Registration & Login APIs
- Test all endpoints with Postman
- Create Postman collection

## Project Timeline
- **Week 1**: Setup & Authentication Foundation
- **Week 2**: Registration & Login APIs
- **Week 3**: JWT Implementation & Security
- **Week 4**: Password Reset & Profile Management
- **Week 5**: Role-Based Access Control & Error Handling
- **Week 6**: Documentation, Testing & Deployment
