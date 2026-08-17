from data import DEFAULT_PASSWORD
from helpers import generate_email


class TestRegistration:
    def test_register_new_user(self, api_client):
        email = generate_email()

        response = api_client.register_user(
            email,
            DEFAULT_PASSWORD
        )

        response_body = response.json()

        assert response.status_code == 201
        assert response_body["user"]["email"] == email
        assert response_body["access_token"]["access_token"]

    def test_register_user_with_existing_email(self, api_client):
        email = generate_email()

        api_client.register_user(
            email,
            DEFAULT_PASSWORD
        )

        response = api_client.register_user(
            email,
            DEFAULT_PASSWORD
        )

        response_body = response.json()

        assert response.status_code == 400
        assert response_body["message"] == "Почта уже используется"