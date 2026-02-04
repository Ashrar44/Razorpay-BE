from passlib.context import CryptContext
from database import db
from utils.jwt_utils import create_access_token
import uuid

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

async def signup_user(name: str, email: str, phone: str = None, password: str = None):
    connection = db.get_connection()
    if not connection:
        return {"success": False, "message": "Database connection failed"}

    try:
        cursor = connection.cursor()
        user_id = str(uuid.uuid4())
        hashed_password = hash_password(password)

        # 1️⃣ Check existing email
        cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
        if cursor.fetchone():
            return {"success": False, "message": "Email already registered"}

        # 2️⃣ INSERT user (THIS WAS MISSING ❌)
        insert_query = """
        INSERT INTO users (user_id, name, email, phone, password)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(insert_query, (user_id, name, email, phone, hashed_password))

        # 3️⃣ Commit
        connection.commit()

        return {
            "success": True,
            "message": "User registered successfully",
            "user_id": user_id
        }

    except Exception as e:
        return {"success": False, "message": str(e)}

    finally:
        cursor.close()
        connection.close()


async def login_user(email: str, password: str):
    connection = db.get_connection()
    if not connection:
        return {"success": False, "message": "Database connection failed"}

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT user_id, name, email, password
        FROM users
        WHERE email = %s OR name = %s
        """
        cursor.execute(query, (email, email))
        user = cursor.fetchone()

        if not user:
            return {"success": False, "message": "Invalid credentials"}

        if not verify_password(password, user["password"]):
            return {"success": False, "message": "Invalid credentials"}

        token = create_access_token({
            "user_id": user["user_id"],
            "email": user["email"]
        })

        return {
            "success": True,
            "message": "Login successful",
            "token": token,
            "user": {
                "user_id": user["user_id"],
                "name": user["name"]
            }
        }

    except Exception as e:
        return {"success": False, "message": str(e)}

    finally:
        cursor.close()
        connection.close()
