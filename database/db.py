# database/db.py

from pymongo import MongoClient
from config import Config

# Connect to MongoDB
client = MongoClient(Config.MONGO_URI)

# Select Database
db = client[Config.DATABASE_NAME]

# Collections
users = db["users"]
tickets = db["tickets"]
comments = db["comments"]
activities = db["activities"]