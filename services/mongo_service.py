from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")
db = client["triage_system_db"]
collection = db["triage_requests"]

def save_to_db(features, triage, reason):
    data = {
        "features": features,
        "triage": triage,
        "reason": reason,
        "timestamp": datetime.utcnow()
    }
    collection.insert_one(data)
