class TestAuthorization:
    def test_login_registered_user(self, api_client, registered_user):
        response = api_client.login_user(
            registered_user["email"],
            registered_user["password"]
        )

        response_body = response.json()

        assert response.status_code == 201
        assert response_body["user"]["email"] == registered_user["email"]
        assert response_body["token"]["access_token"]