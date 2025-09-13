import os
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "assessment_db"

client = AsyncIOMotorClient(MONGO_URI)
db = client[DB_NAME]
employees_collection = db.get_collection("employees")


async def init_db():
    # Ensure unique index on employee_id
    await employees_collection.create_index("employee_id", unique=True)

    # MongoDB JSON Schema validation
    employee_schema = {
        "bsonType": "object",
        "required": ["employee_id", "name", "department", "salary", "joining_date", "skills"],
        "properties": {
            "employee_id": {"bsonType": "string"},
            "name": {"bsonType": "string"},
            "department": {"bsonType": "string"},
            "salary": {"bsonType": "int"},
            "joining_date": {"bsonType": "string"},
            "skills": {
                "bsonType": "array",
                "items": {"bsonType": "string"}
            }
        }
    }

    try:
        # Try to create collection with schema
        await db.create_collection(
            "employees",
            validator={"$jsonSchema": employee_schema}
        )
    except Exception:
        # If it already exists, update the schema instead
        await db.command({
            "collMod": "employees",
            "validator": {"$jsonSchema": employee_schema}
        })
