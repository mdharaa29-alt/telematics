from fastapi import APIRouter
from app.schemas.telematics_schema import TelematicsBase
from utils.response import success_response, validation_error, server_error
from app.db.database import get_database
from datetime import datetime

router = APIRouter()
db = get_database()
telematics_collection = db["telematics"]

# ---------------- POST: Add a record ----------------
@router.post("/telematics")
def create_telematics(data: TelematicsBase):
    errors = {}
    if data.latitude is None:
        errors["latitude"] = "Latitude is required"
    if data.longitude is None:
        errors["longitude"] = "Longitude is required"
    if data.speed is None:
        errors["speed"] = "Speed is required"
    if data.timestamp is None:
        errors["timestamp"] = "Timestamp is required"

    if errors:
        return validation_error(errors)

    try:
        payload = {
            "user_id": data.user_id,
            "latitude": data.latitude,
            "longitude": data.longitude,
            "speed": data.speed,
            "timestamp": data.timestamp,
            "createdAt": datetime.utcnow(),
            "updatedAt": datetime.utcnow()
        }

        result = telematics_collection.insert_one(payload)
        payload["_id"] = str(result.inserted_id)

        return success_response("Telematics data stored successfully", payload)

    except Exception as e:
        print("ERROR:", e)
        return server_error()

# ---------------- GET: All records ----------------
@router.get("/telematics")
def get_all_telematics():
    try:
        records = list(telematics_collection.find({}))
        for r in records:
            r["_id"] = str(r["_id"])
        return success_response("All telematics records fetched successfully", records)
    except Exception as e:
        print("ERROR:", e)
        return server_error()

# ---------------- GET: By user_id ----------------
@router.get("/telematics/{user_id}")
def get_telematics_by_user(user_id: str):
    try:
        records = list(telematics_collection.find({"user_id": user_id}))
        for r in records:
            r["_id"] = str(r["_id"])
        return success_response(f"Telematics data for user {user_id}", records)
    except Exception as e:
        print("ERROR:", e)
        return server_error()

# ---------------- PUT: Update record by _id ----------------
@router.put("/telematics/{record_id}")
def update_telematics(record_id: str, data: TelematicsBase):
    try:
        update_data = {
            "user_id": data.user_id,
            "latitude": data.latitude,
            "longitude": data.longitude,
            "speed": data.speed,
            "timestamp": data.timestamp,
            "updatedAt": datetime.utcnow()
        }
        result = telematics_collection.update_one(
            {"_id": ObjectId(record_id)},
            {"$set": update_data}
        )
        if result.matched_count == 0:
            return validation_error({"record_id": "Record not found"})
        return success_response("Telematics record updated successfully", update_data)
    except Exception as e:
        print("ERROR:", e)
        return server_error()

# ---------------- DELETE: Delete record by _id ----------------
@router.delete("/telematics/{record_id}")
def delete_telematics(record_id: str):
    try:
        result = telematics_collection.delete_one({"_id": ObjectId(record_id)})
        if result.deleted_count == 0:
            return validation_error({"record_id": "Record not found"})
        return success_response("Telematics record deleted successfully", {"_id": record_id})
    except Exception as e:
        print("ERROR:", e)
        return server_error()
