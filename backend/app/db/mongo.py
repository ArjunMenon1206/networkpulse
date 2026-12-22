from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')

db = client['networkpulse']

try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")
except Exception as e:
    print(f"MongoDB connection failed: {e}")

    