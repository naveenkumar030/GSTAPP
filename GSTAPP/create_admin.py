"""
Quick script to create/reset an admin user directly in MongoDB.
Run: python create_admin.py
 Set ADMIN_PASSWORD in the local .env file before running.
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from dotenv import load_dotenv
import os

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

MONGODB_URI = os.environ["MONGODB_URI"]

EMAIL = "admin@gstrecon.in"
PASSWORD = os.environ["ADMIN_PASSWORD"]
NAME = "Admin User"

async def create_admin():
    client = AsyncIOMotorClient(
        MONGODB_URI,
        serverSelectionTimeoutMS=15000,
    )
    db = client.get_default_database("gstrecounciliation_user")
    users = db.users

    hashed = bcrypt.hashpw(PASSWORD.encode(), bcrypt.gensalt()).decode()

    result = await users.update_one(
        {"email": EMAIL},
        {"$set": {"name": NAME, "email": EMAIL, "password": hashed, "active": True}},
        upsert=True,
    )

    if result.upserted_id:
        print(f"[OK] Created new admin user: {EMAIL}")
    else:
        print(f"[OK] Updated existing user to active: {EMAIL}")

    print(f"\nLogin credentials:")
    print(f"   Email:    {EMAIL}")
    print("[OK] Admin account configured.")
    print(f"\nGo to: http://127.0.0.1:8000/login")

    client.close()

asyncio.run(create_admin())
