# University Admission Portal - FastAPI (Async, Tortoise ORM)

This is a complete **University Admission Portal** built using **FastAPI** with **async** support using **Tortoise ORM**. The application supports multiple roles (`admin`, `staff`, `student`, `professor`) and provides CRUD operations for courses and admission applications.

---

## Features

- **User Roles:** `admin`, `staff`, `student`, `professor`
- **Authentication:** JWT-based authentication
- **Course Management:** Professors, staff, and admin can add, update, delete courses
- **Admission Applications:** Students can apply to courses; admins/staff/professors can review
- **Async ORM:** Full async support with Tortoise ORM
- **Password Hashing:** Secure password storage with bcrypt

---

## Project Structure

university_portal/
│
├── app/
│ ├── main.py # FastAPI application
│ ├── database.py # Tortoise ORM initialization
│ ├── models/
│ │ ├── users.py # User model with roles
│ │ └── university.py # Courses & AdmissionApplication models
│ ├── schemas/
│ │ ├── users.py # Pydantic schemas for User
│ │ └── university.py # Pydantic schemas for Course and Admission
│ ├── routes/
│ │ ├── auth.py # Authentication routes
│ │ ├── courses.py # Course routes
│ │ └── admissions.py # Admission application routes
│ └── utils/
│ └── jwt_handler.py # JWT token handling
│
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## Installation

1. **Clone the repository:**

```bash
git clone <your-repo-url>
cd university_portal

    Create a virtual environment:

python3 -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

    Install dependencies:

pip install -r requirements.txt

Environment Variables

Create a .env file in the project root:

SECRET_KEY=your_super_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

Running the Application

Start the FastAPI server:

uvicorn app.main:app --reload
