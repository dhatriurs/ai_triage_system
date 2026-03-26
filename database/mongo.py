from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["triage_system_db"]
records = db["triage_records"]
