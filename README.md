# Healthcare Backend

A RESTful backend system for a healthcare application built with **Django**, **Django REST Framework**, **PostgreSQL**, and **JWT Authentication**.

---

## Tech Stack

- Python 3.14
- Django 6.0.6
- Django REST Framework 3.17.1
- djangorestframework-simplejwt 5.5.1
- PostgreSQL
- python-decouple

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/abhitsahu/Healthcare-Backend.git
cd Healthcare-Backend
```

---

### 2. Install Dependencies

> Make sure Python 3 is installed on your system.

```bash
python3 -m pip install --user --break-system-packages -r requirements.txt
```

Add local bin to PATH (required to run `django-admin` and related commands):

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
echo 'export PYTHONPATH="$HOME/.local/lib/python3.14/site-packages:$PYTHONPATH"' >> ~/.bashrc
source ~/.bashrc
```

---

### 3. Configure Environment Variables

Create a `.env` file in the project root by copying the example below:

```bash
cp .env.example .env
```

Then open `.env` and fill in your values:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your-postgres-password
DB_HOST=localhost
DB_PORT=5432
```

---

### 4. Set Up PostgreSQL Database

Log into PostgreSQL and create the database:

```bash
sudo -u postgres psql -c "ALTER USER postgres WITH PASSWORD 'your-postgres-password';"
sudo -u postgres psql -c "CREATE DATABASE healthcare_db;"
```

---

### 5. Run Migrations

```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

---

### 6. Start the Development Server

```bash
python3 manage.py runserver
```

Server runs at: `http://127.0.0.1:8000/`

---

## Environment Variables Reference

Create a `.env` file in the root of the project. Use `.env.example` as a template.

| Variable | Description | Example |
|---|---|---|
| `SECRET_KEY` | Django secret key | `django-insecure-...` |
| `DEBUG` | Debug mode | `True` |
| `DB_NAME` | PostgreSQL database name | `healthcare_db` |
| `DB_USER` | PostgreSQL username | `postgres` |
| `DB_PASSWORD` | PostgreSQL password | `postgres` |
| `DB_HOST` | Database host | `localhost` |
| `DB_PORT` | Database port | `5432` |

---

## Project Structure

```
Healthcare-Backend/
├── manage.py
├── .env                      # Environment variables (not committed)
├── .env.example              # Example env file
├── requirements.txt
├── config/                   # Project settings and root URLs
│   ├── settings.py
│   └── urls.py
├── authentication/           # Custom User model, register, login
├── patients/                 # Patient CRUD
├── doctors/                  # Doctor CRUD
└── mappings/                 # Patient-Doctor mapping
```

---

## API Documentation

Base URL: `http://127.0.0.1:8000`

> All protected endpoints require the header:
> `Authorization: Bearer <access_token>`
>
> Get the access token from `POST /api/auth/login/`

---

## Authentication APIs

---

### 1. Register User

**POST** `/api/auth/register/`

Registers a new user account. Returns the created user object (password excluded).

**Authentication:** Not required

**Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "Password123"
}
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/auth/register/' \
--header 'Content-Type: application/json' \
--data '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "Password123"
}'
```

**Success Response — `201 Created`:**
```json
{
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
}
```

**Error Responses:**

`400` — Email already exists:
```json
{
    "email": ["user with this email already exists."]
}
```

`400` — Password too short:
```json
{
    "password": ["Ensure this field has at least 8 characters."]
}
```

`400` — Missing required field:
```json
{
    "name": ["This field is required."]
}
```

---

### 2. Login User

**POST** `/api/auth/login/`

Authenticates a user and returns JWT access and refresh tokens.

**Authentication:** Not required

**Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
    "email": "john@example.com",
    "password": "Password123"
}
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/auth/login/' \
--header 'Content-Type: application/json' \
--data '{
    "email": "john@example.com",
    "password": "Password123"
}'
```

**Success Response — `200 OK`:**
```json
{
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Error Responses:**

`401` — Invalid credentials:
```json
{
    "detail": "No active account found with the given credentials"
}
```

`400` — Missing field:
```json
{
    "email": ["This field is required."]
}
```

---

## Patient APIs

---

### 3. Create Patient

**POST** `/api/patients/`

Creates a new patient record linked to the authenticated user.

**Authentication:** Required

**Headers:**
```
Content-Type: application/json
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
    "first_name": "Jane",
    "last_name": "Smith",
    "age": 30,
    "gender": "Female",
    "phone": "1234567890",
    "address": "123 Main Street, New York, NY"
}
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/patients/' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer <access_token>' \
--data '{
    "first_name": "Jane",
    "last_name": "Smith",
    "age": 30,
    "gender": "Female",
    "phone": "1234567890",
    "address": "123 Main Street, New York, NY"
}'
```

**Success Response — `201 Created`:**
```json
{
    "id": 1,
    "first_name": "Jane",
    "last_name": "Smith",
    "age": 30,
    "gender": "Female",
    "phone": "1234567890",
    "address": "123 Main Street, New York, NY",
    "created_at": "2026-06-26T10:56:36.567126Z",
    "updated_at": "2026-06-26T10:56:36.567134Z"
}
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`400` — Invalid age:
```json
{
    "age": ["Age must be a positive number."]
}
```

`400` — Missing field:
```json
{
    "first_name": ["This field is required."]
}
```

---

### 4. List Patients

**GET** `/api/patients/`

Returns all patients created by the authenticated user only.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/patients/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `200 OK`:**
```json
[
    {
        "id": 1,
        "first_name": "Jane",
        "last_name": "Smith",
        "age": 30,
        "gender": "Female",
        "phone": "1234567890",
        "address": "123 Main Street, New York, NY",
        "created_at": "2026-06-26T10:56:36.567126Z",
        "updated_at": "2026-06-26T10:56:36.567134Z"
    },
    {
        "id": 2,
        "first_name": "Robert",
        "last_name": "Johnson",
        "age": 45,
        "gender": "Male",
        "phone": "9876543210",
        "address": "456 Oak Avenue, Chicago, IL",
        "created_at": "2026-06-26T11:00:00.000000Z",
        "updated_at": "2026-06-26T11:00:00.000000Z"
    }
]
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

---

### 5. Get Patient by ID

**GET** `/api/patients/{id}/`

Returns details of a specific patient. Only accessible if created by the authenticated user.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/patients/1/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `200 OK`:**
```json
{
    "id": 1,
    "first_name": "Jane",
    "last_name": "Smith",
    "age": 30,
    "gender": "Female",
    "phone": "1234567890",
    "address": "123 Main Street, New York, NY",
    "created_at": "2026-06-26T10:56:36.567126Z",
    "updated_at": "2026-06-26T10:56:36.567134Z"
}
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`404` — Not found or belongs to another user:
```json
{
    "detail": "No Patient matches the given query."
}
```

---

### 6. Update Patient

**PUT** `/api/patients/{id}/`

Fully updates a patient record. All fields are required.

**Authentication:** Required

**Headers:**
```
Content-Type: application/json
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
    "first_name": "Jane",
    "last_name": "Doe",
    "age": 31,
    "gender": "Female",
    "phone": "1234567890",
    "address": "789 Pine Road, Boston, MA"
}
```

**cURL:**
```bash
curl --location --request PUT 'http://127.0.0.1:8000/api/patients/1/' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer <access_token>' \
--data '{
    "first_name": "Jane",
    "last_name": "Doe",
    "age": 31,
    "gender": "Female",
    "phone": "1234567890",
    "address": "789 Pine Road, Boston, MA"
}'
```

**Success Response — `200 OK`:**
```json
{
    "id": 1,
    "first_name": "Jane",
    "last_name": "Doe",
    "age": 31,
    "gender": "Female",
    "phone": "1234567890",
    "address": "789 Pine Road, Boston, MA",
    "created_at": "2026-06-26T10:56:36.567126Z",
    "updated_at": "2026-06-26T11:30:00.000000Z"
}
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`404` — Not found:
```json
{
    "detail": "No Patient matches the given query."
}
```

`400` — Invalid age:
```json
{
    "age": ["Age must be a positive number."]
}
```

---

### 7. Delete Patient

**DELETE** `/api/patients/{id}/`

Permanently deletes a patient record.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location --request DELETE 'http://127.0.0.1:8000/api/patients/1/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `204 No Content`:** *(no body)*

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`404` — Not found:
```json
{
    "detail": "No Patient matches the given query."
}
```

---

## Doctor APIs

---

### 8. Create Doctor

**POST** `/api/doctors/`

Creates a new doctor record. Any authenticated user can create doctors.

**Authentication:** Required

**Headers:**
```
Content-Type: application/json
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
    "first_name": "Alice",
    "last_name": "Brown",
    "specialization": "Cardiology",
    "phone": "9876543210",
    "email": "alice@hospital.com"
}
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/doctors/' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer <access_token>' \
--data '{
    "first_name": "Alice",
    "last_name": "Brown",
    "specialization": "Cardiology",
    "phone": "9876543210",
    "email": "alice@hospital.com"
}'
```

**Success Response — `201 Created`:**
```json
{
    "id": 1,
    "first_name": "Alice",
    "last_name": "Brown",
    "specialization": "Cardiology",
    "phone": "9876543210",
    "email": "alice@hospital.com",
    "created_at": "2026-06-26T10:56:36.520538Z",
    "updated_at": "2026-06-26T10:56:36.520546Z"
}
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`400` — Invalid email format:
```json
{
    "email": ["Enter a valid email address."]
}
```

`400` — Missing field:
```json
{
    "specialization": ["This field is required."]
}
```

---

### 9. List Doctors

**GET** `/api/doctors/`

Returns a list of all doctors in the system.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/doctors/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `200 OK`:**
```json
[
    {
        "id": 1,
        "first_name": "Alice",
        "last_name": "Brown",
        "specialization": "Cardiology",
        "phone": "9876543210",
        "email": "alice@hospital.com",
        "created_at": "2026-06-26T10:56:36.520538Z",
        "updated_at": "2026-06-26T10:56:36.520546Z"
    },
    {
        "id": 2,
        "first_name": "James",
        "last_name": "Wilson",
        "specialization": "Neurology",
        "phone": "5551234567",
        "email": "james@hospital.com",
        "created_at": "2026-06-26T11:00:00.000000Z",
        "updated_at": "2026-06-26T11:00:00.000000Z"
    }
]
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

---

### 10. Get Doctor by ID

**GET** `/api/doctors/{id}/`

Returns details of a specific doctor.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/doctors/1/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `200 OK`:**
```json
{
    "id": 1,
    "first_name": "Alice",
    "last_name": "Brown",
    "specialization": "Cardiology",
    "phone": "9876543210",
    "email": "alice@hospital.com",
    "created_at": "2026-06-26T10:56:36.520538Z",
    "updated_at": "2026-06-26T10:56:36.520546Z"
}
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`404` — Not found:
```json
{
    "detail": "No Doctor matches the given query."
}
```

---

### 11. Update Doctor

**PUT** `/api/doctors/{id}/`

Fully updates a doctor record. All fields are required.

**Authentication:** Required

**Headers:**
```
Content-Type: application/json
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
    "first_name": "Alice",
    "last_name": "Brown",
    "specialization": "Neurology",
    "phone": "9876543210",
    "email": "alice@hospital.com"
}
```

**cURL:**
```bash
curl --location --request PUT 'http://127.0.0.1:8000/api/doctors/1/' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer <access_token>' \
--data '{
    "first_name": "Alice",
    "last_name": "Brown",
    "specialization": "Neurology",
    "phone": "9876543210",
    "email": "alice@hospital.com"
}'
```

**Success Response — `200 OK`:**
```json
{
    "id": 1,
    "first_name": "Alice",
    "last_name": "Brown",
    "specialization": "Neurology",
    "phone": "9876543210",
    "email": "alice@hospital.com",
    "created_at": "2026-06-26T10:56:36.520538Z",
    "updated_at": "2026-06-26T11:30:00.000000Z"
}
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`404` — Not found:
```json
{
    "detail": "No Doctor matches the given query."
}
```

`400` — Invalid email:
```json
{
    "email": ["Enter a valid email address."]
}
```

---

### 12. Delete Doctor

**DELETE** `/api/doctors/{id}/`

Permanently deletes a doctor record.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location --request DELETE 'http://127.0.0.1:8000/api/doctors/1/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `204 No Content`:** *(no body)*

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`404` — Not found:
```json
{
    "detail": "No Doctor matches the given query."
}
```

---

## Patient-Doctor Mapping APIs

---

### 13. Create Mapping

**POST** `/api/mappings/`

Assigns a doctor to a patient. Prevents duplicate assignments.

**Authentication:** Required

**Headers:**
```
Content-Type: application/json
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
    "patient_id": 1,
    "doctor_id": 1
}
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/mappings/' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer <access_token>' \
--data '{
    "patient_id": 1,
    "doctor_id": 1
}'
```

**Success Response — `201 Created`:**
```json
{
    "id": 1,
    "patient": {
        "id": 1,
        "first_name": "Jane",
        "last_name": "Smith"
    },
    "doctor": {
        "id": 1,
        "first_name": "Alice",
        "last_name": "Brown",
        "specialization": "Cardiology"
    },
    "assigned_at": "2026-06-26T10:56:36.613245Z"
}
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`400` — Duplicate mapping:
```json
{
    "non_field_errors": ["This patient-doctor mapping already exists."]
}
```

`400` — Patient does not exist:
```json
{
    "patient_id": ["Invalid pk \"99\" - object does not exist."]
}
```

`400` — Doctor does not exist:
```json
{
    "doctor_id": ["Invalid pk \"99\" - object does not exist."]
}
```

---

### 14. List All Mappings

**GET** `/api/mappings/`

Returns all patient-doctor mappings in the system.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/mappings/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `200 OK`:**
```json
[
    {
        "id": 1,
        "patient": {
            "id": 1,
            "first_name": "Jane",
            "last_name": "Smith"
        },
        "doctor": {
            "id": 1,
            "first_name": "Alice",
            "last_name": "Brown",
            "specialization": "Cardiology"
        },
        "assigned_at": "2026-06-26T10:56:36.613245Z"
    },
    {
        "id": 2,
        "patient": {
            "id": 1,
            "first_name": "Jane",
            "last_name": "Smith"
        },
        "doctor": {
            "id": 2,
            "first_name": "James",
            "last_name": "Wilson",
            "specialization": "Neurology"
        },
        "assigned_at": "2026-06-26T11:00:00.000000Z"
    }
]
```

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

---

### 15. Get Doctors for a Patient

**GET** `/api/mappings/patient/{patient_id}/`

Returns all doctors assigned to a specific patient.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location 'http://127.0.0.1:8000/api/mappings/patient/1/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `200 OK`:**
```json
[
    {
        "id": 1,
        "patient": {
            "id": 1,
            "first_name": "Jane",
            "last_name": "Smith"
        },
        "doctor": {
            "id": 1,
            "first_name": "Alice",
            "last_name": "Brown",
            "specialization": "Cardiology"
        },
        "assigned_at": "2026-06-26T10:56:36.613245Z"
    },
    {
        "id": 2,
        "patient": {
            "id": 1,
            "first_name": "Jane",
            "last_name": "Smith"
        },
        "doctor": {
            "id": 2,
            "first_name": "James",
            "last_name": "Wilson",
            "specialization": "Neurology"
        },
        "assigned_at": "2026-06-26T11:00:00.000000Z"
    }
]
```

> Returns `[]` if the patient has no assigned doctors.

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

---

### 16. Delete Mapping

**DELETE** `/api/mappings/{id}/`

Removes a patient-doctor mapping by the mapping's own ID.

**Authentication:** Required

**Headers:**
```
Authorization: Bearer <access_token>
```

**cURL:**
```bash
curl --location --request DELETE 'http://127.0.0.1:8000/api/mappings/1/' \
--header 'Authorization: Bearer <access_token>'
```

**Success Response — `204 No Content`:** *(no body)*

**Error Responses:**

`401` — No token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

`404` — Mapping not found:
```json
{
    "detail": "No PatientDoctorMapping matches the given query."
}
```

---

## Quick Reference

| # | Method | Endpoint | Auth Required | Success Code |
|---|---|---|---|---|
| 1 | POST | `/api/auth/register/` | No | 201 |
| 2 | POST | `/api/auth/login/` | No | 200 |
| 3 | POST | `/api/patients/` | Yes | 201 |
| 4 | GET | `/api/patients/` | Yes | 200 |
| 5 | GET | `/api/patients/{id}/` | Yes | 200 |
| 6 | PUT | `/api/patients/{id}/` | Yes | 200 |
| 7 | DELETE | `/api/patients/{id}/` | Yes | 204 |
| 8 | POST | `/api/doctors/` | Yes | 201 |
| 9 | GET | `/api/doctors/` | Yes | 200 |
| 10 | GET | `/api/doctors/{id}/` | Yes | 200 |
| 11 | PUT | `/api/doctors/{id}/` | Yes | 200 |
| 12 | DELETE | `/api/doctors/{id}/` | Yes | 204 |
| 13 | POST | `/api/mappings/` | Yes | 201 |
| 14 | GET | `/api/mappings/` | Yes | 200 |
| 15 | GET | `/api/mappings/patient/{patient_id}/` | Yes | 200 |
| 16 | DELETE | `/api/mappings/{id}/` | Yes | 204 |
