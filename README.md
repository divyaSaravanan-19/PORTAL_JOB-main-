# 💼 JobConnect — Online Job Portal System
### Built with Django · SQLite / MySQL · Python

---

## 📁 Project Structure

```
jobportal/
├── jobportal/                  # Project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/                   # User auth module
│   ├── models.py               # Custom User (AbstractUser)
│   ├── forms.py                # RegisterForm, LoginForm, ProfileForm
│   ├── views.py                # register, login, logout, profile
│   ├── urls.py
│   └── admin.py
├── jobs/                       # Job listings module
│   ├── models.py               # Job model
│   ├── forms.py                # JobPostForm, JobSearchForm
│   ├── views.py                # home, list, detail, post, edit, delete, dashboard
│   ├── urls.py
│   └── admin.py
├── applications/               # Applications module
│   ├── models.py               # Application model
│   ├── forms.py                # ApplyForm, StatusUpdateForm
│   ├── views.py                # apply, my_apps, applicants, update_status
│   ├── urls.py
│   └── admin.py
├── templates/
│   ├── base.html               # Master layout + navbar
│   ├── home.html               # Landing page
│   ├── 404.html
│   ├── accounts/
│   │   ├── register.html
│   │   ├── login.html
│   │   └── profile.html
│   ├── jobs/
│   │   ├── job_list.html
│   │   ├── job_detail.html
│   │   ├── post_job.html
│   │   ├── dashboard.html
│   │   └── confirm_delete.html
│   └── applications/
│       ├── apply.html
│       ├── my_applications.html
│       ├── application_detail.html
│       └── job_applicants.html
├── static/
│   ├── css/style.css           # Full custom stylesheet
│   └── js/main.js              # Interactive UI JS
├── media/                      # Uploaded resumes & profile pics
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions (VS Code)

### Step 1 — Prerequisites
Make sure you have installed:
- Python 3.10 or higher → https://python.org
- pip (comes with Python)
- VS Code → https://code.visualstudio.com
- Git (optional)

### Step 2 — Open in VS Code
```bash
# Open the project folder in VS Code
code jobportal/
```

### Step 3 — Create Virtual Environment
Open the VS Code terminal (Ctrl+` ) and run:
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate
```

### Step 4 — Install Dependencies
```bash
pip install django pillow
# For MySQL support (optional):
# pip install mysqlclient
```

### Step 5 — Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6 — Create Superuser (Admin)
```bash
python manage.py createsuperuser
# Enter username, email, and password when prompted
```

### Step 7 — Start Development Server
```bash
python manage.py runserver
```

Now open your browser and visit:
- 🌐 Home Page     → http://127.0.0.1:8000/
- 🔑 Admin Panel   → http://127.0.0.1:8000/admin/
- 📋 Browse Jobs   → http://127.0.0.1:8000/jobs/
- 📝 Register      → http://127.0.0.1:8000/accounts/register/

---

## 🗄️ MySQL Configuration (Optional)

To use MySQL instead of SQLite:

1. Create a MySQL database:
```sql
CREATE DATABASE jobportal_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Update `jobportal/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'jobportal_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

3. Install MySQL client:
```bash
pip install mysqlclient
```

4. Re-run migrations:
```bash
python manage.py migrate
```

---

## 👥 User Roles

| Role      | Capabilities                                        |
|-----------|-----------------------------------------------------|
| Job Seeker| Register, search jobs, apply with resume, track status |
| Recruiter | Post jobs, view applicants, update application status |
| Admin     | Full Django admin access to all models              |

---

## 🔗 URL Reference

| URL                                  | Description                  |
|--------------------------------------|------------------------------|
| `/`                                  | Home / Landing page          |
| `/accounts/register/`                | User registration            |
| `/accounts/login/`                   | Login                        |
| `/accounts/logout/`                  | Logout                       |
| `/accounts/profile/`                 | Edit user profile            |
| `/jobs/`                             | Browse & filter jobs         |
| `/jobs/<id>/`                        | Job detail                   |
| `/jobs/post/`                        | Post a job (Recruiter)       |
| `/jobs/<id>/edit/`                   | Edit a job (Recruiter)       |
| `/dashboard/`                        | Role-based dashboard         |
| `/applications/apply/<job_id>/`      | Apply to a job               |
| `/applications/mine/`                | My applications (Seeker)     |
| `/applications/job/<id>/applicants/` | View applicants (Recruiter)  |
| `/admin/`                            | Django admin panel           |

---

## 🧠 Django Concepts Used

- **Models** — `AbstractUser`, `ForeignKey`, `CharField(choices=...)`, `FileField`
- **Forms** — `ModelForm`, `UserCreationForm`, `AuthenticationForm`
- **Authentication** — `login()`, `logout()`, `authenticate()`, `@login_required`
- **File Handling** — `MEDIA_ROOT`, `MEDIA_URL`, `upload_to='resumes/'`
- **Views** — Function-based views, `get_object_or_404`, `Q` objects for search
- **Templates** — Template inheritance (`{% extends %}`), `{% include %}`, filters
- **Admin** — `@admin.register`, `list_display`, `list_filter`, `search_fields`
- **Static Files** — `{% load static %}`, `STATICFILES_DIRS`

---

## 📸 Features Summary

✅ Registration & Login (Role-based: Seeker / Recruiter)  
✅ Job Seeker Dashboard — applications tracker with progress bars  
✅ Recruiter Dashboard — manage listings + view all applicants  
✅ Post Jobs with skills, qualification, salary, deadline  
✅ Advanced Job Search & Filter (title, location, type, experience)  
✅ Resume Upload (PDF/DOC) with Django FileField  
✅ Application Status Updates (Applied → Reviewing → Interview → Hired)  
✅ Cover Letter support  
✅ User Profile editing  
✅ Django Admin Panel  
✅ Responsive design  
✅ Flash messages  

---

*JobConnect — Academic Project | Django + MySQL | 2025*
