from data import BASE_URL


class Endpoints:
    REGISTER = f"{BASE_URL}/api/auth/register"
    LOGIN = f"{BASE_URL}/api/auth/login"
    DELETE_USER = f"{BASE_URL}/api/auth/user"
