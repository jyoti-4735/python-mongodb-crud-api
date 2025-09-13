from fastapi import FastAPI, HTTPException, status, Request, Query,  Depends
from fastapi.encoders import jsonable_encoder
from db import employees_collection, init_db
from models import Employee, EmployeeUpdate
from typing import List
from models import Employee, EmployeeUpdate
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta

from auth import authenticate_user, create_access_token, get_current_user

app = FastAPI(title="Employees API")
@app.on_event("startup")
async def on_startup():
    await init_db()

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": user["username"]}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/employees", status_code=status.HTTP_201_CREATED)
async def create_employee(employee: Employee):
    data = jsonable_encoder(employee)

    # check if employee_id already exists
    existing = await employees_collection.find_one({"employee_id": data["employee_id"]})
    if existing:
        raise HTTPException(status_code=400, detail="employee_id already exists")

    result = await employees_collection.insert_one(data)
    new_doc = await employees_collection.find_one({"_id": result.inserted_id})
    # Convert ObjectId to string
    new_doc["_id"] = str(new_doc["_id"])
    return new_doc

@app.get("/employees/search")
async def search_employees_by_skill(skill: str):
    employees = []
    cursor = employees_collection.find({"skills": skill})
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        employees.append(doc)
    return employees

@app.get("/employees/{employee_id}")
async def get_employee(employee_id: str):
    doc = await employees_collection.find_one({"employee_id": employee_id})
    if not doc:
        raise HTTPException(status_code=404, detail="employee not found")

    doc["_id"] = str(doc["_id"])
    return doc


@app.put("/employees/{employee_id}")
async def update_employee(employee_id: str, payload: EmployeeUpdate):
    update_data = {k: v for k, v in payload.dict().items() if v is not None}
    
    if not update_data:
        raise HTTPException(status_code=400, detail="no data provided to update")

    result = await employees_collection.update_one(
        {"employee_id": employee_id}, {"$set": update_data}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="employee not found")

    doc = await employees_collection.find_one({"employee_id": employee_id})
    doc["_id"] = str(doc["_id"])
    return doc

@app.delete("/employees/{employee_id}")
async def delete_employee(employee_id: str):
    result = await employees_collection.delete_one({"employee_id": employee_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="employee not found")
    return {"detail": "employee deleted successfully"}

@app.get("/employees")
async def list_employees_by_department(
    department: str,
    skip: int = 0,
    limit: int = 10
):
    employees = []
    cursor = (
        employees_collection.find({"department": department})
        .sort("joining_date", -1)
        .skip(skip)
        .limit(limit)
    )
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        employees.append(doc)
    return employees



@app.get("/employees/avg-salary")
async def average_salary_by_department():
    pipeline = [
        {"$group": {"_id": "$department", "average_salary": {"$avg": "$salary"}}}
    ]
    results = []
    async for doc in employees_collection.aggregate(pipeline):
        results.append({"department": doc["_id"], "average_salary": doc["average_salary"]})
    return results



@app.get("/")
async def home():
    return {"message": "Welcome to Junior SDE-I Task API"}
