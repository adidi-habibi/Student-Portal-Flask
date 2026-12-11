
# Student Portal - Full-Stack Web Application

## Overview

Student Portal is a full-stack web application designed to help students manage their courses, calculate their GPA, and track academic assignments through a personalized dashboard.

The application uses Python and Flask for backend development, SQLite for database management, and HTML, CSS, and JavaScript for the user interface.

## Features

- User registration and login
- Secure password hashing
- CSRF protection
- Personalized student dashboard
- Course management
- Automatic credit-weighted GPA calculation
- Assignment management
- Assignment deadline tracking
- Assignment completion tracking
- Overdue assignment detection
- User-specific database records
- Persistent data storage
- Light and dark mode
- Responsive user interface

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| SQLAlchemy | Database operations |
| Flask-Login | User authentication |
| Flask-WTF | CSRF protection |
| HTML | Webpage structure |
| CSS | User interface styling |
| JavaScript | Interactive functionality |
| Git | Version control |
| GitHub | Repository hosting |

## Application Screenshots

### Student Dashboard

![Student Dashboard](Screenshots/Studentportal.png)

### Dark Mode

![Dark Mode](Screenshots/Darkmode.png)

## How It Works

Users create an account and log in to access their personalized dashboard.

Students can add courses, enter credit hours, and select letter grades. The application automatically calculates their GPA using a weighted 4.0 grading scale.

Students can also create assignments, set deadlines, mark assignments as completed, and delete assignments.

All academic information is stored in a SQLite database and associated with the authenticated user's account.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/adidi-habibi/Student-Portal-Flask.git
cd Student-Portal-Flask
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Run the application

```powershell
.\.venv\Scripts\python.exe app.py
```

### 5. Open the application

Navigate to:

http://127.0.0.1:5000

Register an account to begin using the application.

## Project Structure

```text
Student-Portal-Flask/
├── app.py
├── models.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
├── tests/
│   └── test_app.py
└── Screenshots/
    ├── Darkmode.png
    └── Studentportal.png
```

## Security Features

- Password hashing using Werkzeug
- Session-based authentication
- Protected application routes
- Cross-site request forgery protection
- Server-side input validation
- User-specific access controls

## Skills Demonstrated

- Full-stack web development
- Object-oriented programming
- Relational database design
- Backend application development
- Frontend development
- User authentication and authorization
- CRUD operations
- Input validation
- Debugging and troubleshooting
- Git version control

## Future Improvements

- Administrator dashboard
- Automated integration testing
- Course and assignment editing
- Email deadline notifications
- Academic performance analytics
- Cloud deployment
- Production security hardening

## Project Status

Functional local development application created as a personal software development portfolio project.

## Author

Adi Patel

GitHub: https://github.com/adidi-habibi
