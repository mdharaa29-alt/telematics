from app.db.collections import telematics_collection
from app.schemas.telematics_schema import TelematicsCreate
from datetime import datetime


def create_telematics(data: TelematicsCreate):
    result = telematics_collection.insert_one(data.dict())
    return str(result.inserted_id)

def get_all_telematics():
    records = telematics_collection.find()
    return [{"id": str(r["_id"]), **r} for r in records]
