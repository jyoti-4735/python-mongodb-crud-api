# Employee Management API

A RESTful API built with FastAPI and MongoDB, developed as part of the Junior SDE-I assessment.
The API manages employee records, supports CRUD operations, querying, aggregation, and includes authentication and schema validation.

---

##  Tech Stack

* Backend: FastAPI (Python)
* Database: MongoDB (Local)
* Auth: JWT (JSON Web Token)
* Validation: Pydantic (FastAPI) + MongoDB JSON Schema



##  Project Structure


.
├── main.py              # FastAPI entry point
├── db.py                # MongoDB connection
├── models.py            # Pydantic models (Employee, EmployeeUpdate)
├── auth.py              # JWT authentication & password hashing
├── requirements.txt     # Dependencies
└── README.md            # Project documentation

##  Setup Instructions

### 1. Clone repository & create virtual env


git clone <your-repo-link>
cd <project-folder>
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate


### 2. Install dependencies


pip install -r requirements.txt


### 3. Start MongoDB locally


mongod --dbpath <assessment_db>


### 4. Run the FastAPI app


uvicorn main:app --reload


API will be live at 👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)
Swagger docs 👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🗄 Database Setup

Use MongoDB database **`assessment_db`** and collection **`employees`**.

Sample document:

{
  "employee_id": "E123",
  "name": "John Doe",
  "department": "Engineering",
  "salary": 75000,
  "joining_date": "2023-01-15",
  "skills": ["Python", "MongoDB", "APIs"]
}


Ensure index is created:

use assessment_db
db.employees.createIndex({ employee_id: 1 }, { unique: true })


##  Authentication (JWT)

* Dummy credentials:

  * username: `admin`
  * password: `password123`

### Get Token:


curl -X POST "http://127.0.0.1:8000/token" \
 -H "Content-Type: application/x-www-form-urlencoded" \
 -d "username=admin&password=password123"


Response:


{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}


Use token in `Authorization` header:


Authorization: Bearer <JWT_TOKEN>


##  API Endpoints

### Section 2: Core CRUD APIs

* Create Employee → `POST /employees`
* Get Employee by ID → `GET /employees/{employee_id}`
* Update Employee → `PUT /employees/{employee_id}`
* Delete Employee → `DELETE /employees/{employee_id}`

### Section 3: Querying & Aggregation

* **List Employees by Department (with pagination)** → `GET /employees?department=Engineering&skip=0&limit=10`
* **Average Salary by Department** → `GET /employees/avg-salary`
* **Search Employees by Skill** → `GET /employees/search?skill=Python`

### Section 4: Bonus

* ✅ Pagination
* ✅ Index on `employee_id`
* ✅ Schema validation
* ✅ JWT Authentication

---

## 📝 Example Usage

### Create Employee


curl -X POST "http://127.0.0.1:8000/employees" \
 -H "Authorization: Bearer <JWT_TOKEN>" \
 -H "Content-Type: application/json" \
 -d '{
     "employee_id": "E123", 
  "name": "John Doe", 
  "department": "Engineering", 
  "salary": 75000, 
  "joining_date": "2023-01-15", 
  "skills": ["Python", "MongoDB", "APIs"] 
 }'


### Get Employees by Department


curl -X GET "http://127.0.0.1:8000/employees?department=Engineering&skip=0&limit=5"


### Average Salary


curl -X GET "http://127.0.0.1:8000/employees/avg-salary"

### Search by Skill

curl -X GET "http://127.0.0.1:8000/employees/search?skill=Python"


## Status

All requirements from the Python + MongoDB Assessment are implemented:

* CRUD 
* Querying & Aggregation 
* Pagination 
* Index 
* Schema Validation 
* JWT Auth 

