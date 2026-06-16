import uuid


def generate_unique_user():
    unique_part = uuid.uuid4().hex[:10]
    return {
        "email": f"user_{unique_part}@test.com",
        "password": f"Pass_{unique_part}",
        "name": f"User_{unique_part}",
    }
