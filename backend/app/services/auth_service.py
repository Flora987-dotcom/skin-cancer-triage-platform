from app.utils.security import create_access_token, hash_password, verify_password


DEMO_USERS = {}


def register_user(name: str, email: str, password: str, role: str) -> dict:
    DEMO_USERS[email] = {
        "id": len(DEMO_USERS) + 1,
        "name": name,
        "email": email,
        "password_hash": hash_password(password),
        "role": role,
    }
    return DEMO_USERS[email]


def login_user(email: str, password: str) -> dict | None:
    user = DEMO_USERS.get(email)
    if not user:
        return None
    if not verify_password(password, user["password_hash"]):
        return None

    return {
        "access_token": create_access_token(subject=email, role=user["role"]),
        "role": user["role"],
    }
