import requests

from endpoints import Endpoints


class StellarBurgersApi:
    @staticmethod
    def register_user(user: dict) -> requests.Response:
        return requests.post(Endpoints.REGISTER, json=user)

    @staticmethod
    def delete_user(token: str) -> requests.Response:
        return requests.delete(
            Endpoints.DELETE_USER,
            headers={"Authorization": token},
        )
