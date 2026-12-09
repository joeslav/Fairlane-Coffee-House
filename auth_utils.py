
import bcrypt
from pymongo.errors import DuplicateKeyError, PyMongoError

from Database import get_users_collection


def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")

    if len(password_bytes) > 72:
        raise ValueError("Password must be 72 bytes or fewer.")

    return bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    ).decode("utf-8")


def register_user(name: str, email: str, password: str):
    name = name.strip()
    email = email.strip().lower()

    if not name or not email:
        return False, "Please enter your name and email."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    if len(password.encode("utf-8")) > 72:
        return False, "Password must be 72 bytes or fewer."

    try:
        users = get_users_collection()

        password_hash = hash_password(password)

        user = {
            "name": name,
            "email": email,
            "password_hash": password_hash,
            "role": "customer"
        }

        users.insert_one(user)

        return True, "Account created successfully!"

    except DuplicateKeyError:
        return False, "An account with this email already exists."

    except (PyMongoError, ValueError) as error:
        return False, f"Unable to create account: {error}"


def authenticate_user(email: str, password: str):
    email = email.strip().lower()

    try:
        users = get_users_collection()

        user = users.find_one({"email": email})

        if not user:
            return None

        stored_hash = user.get("password_hash")

        if not isinstance(stored_hash, str):
            return None

        password_bytes = password.encode("utf-8")

        if len(password_bytes) > 72:
            return None

        if bcrypt.checkpw(
            password_bytes,
            stored_hash.encode("utf-8")
        ):
            user.pop("password_hash", None)
            user.pop("_id", None)
            return user

    except (PyMongoError, ValueError, TypeError):
        return None

    return None
