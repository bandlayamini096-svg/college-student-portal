# College Portal - Complete Setup Guide

## Project Overview
A complete college management system with Django REST Framework backend and React frontend. This project covers all aspects of a college portal including student enrollment, attendance tracking, marks management, and fee handling.

## Technology Stack
- **Backend**: Django 4.2 + Django REST Framework + MySQL
- **Frontend**: React 18 + Tailwind CSS + Axios
- **Authentication**: JWT (JSON Web Tokens)
- **API Documentation**: Swagger/OpenAPI
- **Database**: MySQL 8.0+

## Project Structure
```
project/
├── college_portal/          # Django backend
│   ├── config/             # Django configuration
│   ├── core/               # Main app
│   │   ├── models.py       # Database models
│   │   ├── serializers.py  # API serializers
│   │   ├── views.py        # Authentication views
│   │   ├── student_views.py# Student endpoints
│   │   ├── faculty_views.py# Faculty endpoints
│   │   ├── admin_views.py  # Admin endpoints
│   │   ├── authentication.py # JWT auth
│   │   └── urls/           # URL routing
│   ├── manage.py
│   └── requirements.txt
├── frontend/                # React frontend
│   ├── src/
│   │   ├── pages/          # Page components
│   │   ├── components/     # Reusable components
│   │   ├── hooks/          # Custom hooks
│   │   ├── store/          # State management (Zustand)
│   │   ├── utils/          # Utilities
│   │   └── config/         # API configuration
│   └── package.json
├── College_Portal_API.postman_collection.json  # Postman collection
└── README.md
```

## Prerequisites
- Python 3.9+
- Node.js 16+
- MySQL 8.0+
- Git
- Postman (for API testing)

## Setup Instructions

### Backend Setup

#### 1. Create Virtual Environment
```bash
cd college_portal
python -m venv venv
source venv/Scripts/activate  # Windows
# or
source venv/bin/activate      # Mac/Linux
```

#### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 3. Database Configuration

**Create MySQL Database:**
```sql
CREATE DATABASE college_portal CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'college_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON college_portal.* TO 'college_user'@'localhost';
FLUSH PRIVILEGES;
```

**Create `.env` file:**
```bash
cp .env.example .env
```

**Edit `.env` with your values:**
```env
DB_NAME=college_portal
DB_USER=college_user
DB_PASSWORD=secure_password
DB_HOST=localhost
DB_PORT=3306
SECRET_KEY=your-secret-key-here
JWT_SECRET=your-jwt-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

#### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 5. Create Superuser
```bash
python manage.py createsuperuser
```

#### 6. Run Development Server
```bash
python manage.py runserver
```

Backend will be available at: `http://localhost:8000`
Admin Panel: `http://localhost:8000/admin/`
API Docs: `http://localhost:8000/api/docs/`

### Frontend Setup

#### 1. Install Dependencies
```bash
cd ../frontend
npm install
```

#### 2. Configure Environment
The `.env` file is already set up to point to `http://localhost:8000/api`

#### 3. Run Development Server
```bash
npm start
```

Frontend will be available at: `http://localhost:3000`

## API Testing with Postman

### Import Collection
1. Open Postman
2. Click "Import"
3. Select `College_Portal_API.postman_collection.json`
4. Postman will import all API endpoints

### Sample Test Flow
1. **Register**: Use Student Register endpoint
2. **Login**: Use Student Login endpoint - save the JWT token
3. **Set Authorization**: In Postman, go to Authorization tab → Type: Bearer Token → Paste token
4. **Test Protected Endpoints**: Try Student Profile, Enrollments, etc.

## API Endpoints Overview

### Authentication (Week 2)
- `POST /api/auth/student/register` - Register new student
- `POST /api/auth/student/login` - Student login
- `POST /api/auth/faculty/register` - Register new faculty
- `POST /api/auth/faculty/login` - Faculty login
- `POST /api/auth/admin/register` - Register new admin
- `POST /api/auth/admin/login` - Admin login

### Password Management (Week 4)
- `POST /api/auth/forgot-password` - Send reset email
- `POST /api/auth/reset-password` - Reset with token
- `POST /api/auth/change-password` - Change password (authenticated)

### Student Endpoints (Week 4-5)
- `GET /api/student/profile` - Get student profile
- `PUT /api/student/profile/update` - Update profile
- `GET /api/student/enrollments` - Get enrolled courses
- `POST /api/student/enroll` - Enroll in course
- `GET /api/student/attendance` - View attendance
- `GET /api/student/marks` - View marks
- `GET /api/student/fees` - View fee details
- `POST /api/student/fees/pay` - Make fee payment

### Faculty Endpoints (Week 4-5)
- `GET /api/faculty/profile` - Get faculty profile
- `GET /api/faculty/courses` - Get assigned courses
- `POST /api/faculty/attendance/mark` - Mark attendance
- `GET /api/faculty/attendance/course` - View course attendance
- `GET /api/faculty/attendance/student` - View student attendance

### Admin Endpoints (Week 5-6)
- `GET /api/admin/dashboard` - Admin dashboard stats
- `GET /api/admin/students` - View all students
- `GET /api/admin/faculty` - View all faculty
- `GET /api/admin/subjects` - View all subjects
- `POST /api/admin/subjects/create` - Create subject
- `GET /api/admin/courses` - View all courses
- `POST /api/admin/courses/create` - Create course
- `GET /api/admin/announcements` - View announcements
- `POST /api/admin/announcements/create` - Create announcement
- `GET /api/admin/fee-structures` - View fee structures
- `POST /api/admin/fee-structures/create` - Create fee structure

## Database Schema Visualization

### User Models
- **STUDENT** - Students with roll number, branch, semester
- **FACULTY** - Faculty members with department, designation
- **ADMIN** - Administrators with different roles

### Academic Models
- **SUBJECT** - Course subjects
- **COURSE** - Faculty teaching a subject
- **ENROLLMENT** - Student enrollment in courses
- **ATTENDANCE** - Attendance records
- **MARKS** - Student marks and grades

### Fee Management
- **FEE_STRUCTURE** - Fee details by branch/semester
- **FEE_PAYMENT** - Payment records

### Other
- **ANNOUNCEMENT** - System announcements
- **PASSWORD_RESET_TOKEN** - Password reset tokens

## Development Workflow

### Week 1: ✅ Complete
- Project structure created
- Models implemented
- Serializers created
- Configuration done

### Week 2: In Progress
- Registration & Login APIs
- Test with Postman
- Create Postman collection

### Week 3: Upcoming
- JWT enhancements
- Security hardening
- Token refresh endpoints

### Week 4: Upcoming
- Password reset functionality
- Profile management endpoints
- Email integration

### Week 5: Upcoming
- RBAC (Role-Based Access Control)
- Comprehensive error handling
- Endpoint protection

### Week 6: Upcoming
- Swagger documentation
- Unit tests (70%+ coverage)
- Deployment setup
- Production README

## Testing Checklist

- [ ] All authentication endpoints working
- [ ] Student can register and login
- [ ] Faculty can register and login
- [ ] Admin can register and login
- [ ] JWT tokens are generated correctly
- [ ] Protected endpoints require authentication
- [ ] Password validation works
- [ ] Email sending works
- [ ] Student profile update works
- [ ] Fee payment processing works
- [ ] Attendance marking works
- [ ] Error handling is proper

## Deployment

### Backend Deployment (Render)
1. Push code to GitHub
2. Connect repository to Render
3. Set environment variables
4. Deploy

### Frontend Deployment (Vercel)
1. Push code to GitHub
2. Connect repository to Vercel
3. Set REACT_APP_API_URL to deployed backend
4. Deploy

## Troubleshooting

### Database Connection Issues
```bash
# Check MySQL is running
mysql -u root -p

# Verify credentials in .env
# Recreate database if needed
```

### JWT Token Issues
- Ensure JWT_SECRET is set correctly
- Check token expiration time
- Verify Bearer token format in headers

### CORS Issues
- Check CORS_ALLOWED_ORIGINS in settings
- Verify frontend is running on allowed origin

### Migration Issues
```bash
# Reset migrations (development only)
python manage.py migrate core zero
python manage.py migrate
```

## Support

For issues or questions:
1. Check the code comments
2. Review API documentation at `/api/docs/`
3. Check Postman collection for examples
4. Review error messages in Django logs

## Additional Resources
- [Django REST Framework Docs](https://www.django-rest-framework.org/)
- [React Documentation](https://react.dev/)
- [Tailwind CSS Docs](https://tailwindcss.com/)
- [JWT.io](https://jwt.io/)

---

**Last Updated**: May 9, 2026
**Project Status**: Week 1 Complete, Week 2 In Progress
