import os
import asyncio
from database import db
from utils import get_password_hash

async def main():
    users = db.users
    name = "Default User"
    email = "bayyanaveen15@gmail.com"
    password = os.environ["DEFAULT_USER_PASSWORD"]
    hashed_pw = get_password_hash(password)
    
    existing = await users.find_one({"email": email})
    if existing:
        await users.update_one({"email": email}, {"$set": {"name": name, "password": hashed_pw, "active": True}})
        print(f"User {email} updated and activated.")
    else:
        await users.insert_one({
            "name": name,
            "email": email,
            "password": hashed_pw,
            "active": True
        })
        print(f"User {email} created and activated.")
if __name__ == "__main__":
    asyncio.run(main())
