import requests

from data import BASE_URL


class ApiClient:
    def register_user(self, email, password):
        payload = {
            "email": email,
            "password": password,
            "submitPassword": password
        }

        return requests.post(
            f"{BASE_URL}/api/signup",
            json=payload
        )

    def login_user(self, email, password):
        payload = {
            "email": email,
            "password": password
        }

        return requests.post(
            f"{BASE_URL}/api/signin",
            json=payload
        )

    def create_listing(
        self,
        token,
        listing_data,
        image_name,
        image_bytes,
        image_type
    ):
        headers = {
            "Authorization": f"Bearer {token}"
        }

        files = {
            "images": (
                image_name,
                image_bytes,
                image_type
            )
        }

        return requests.post(
            f"{BASE_URL}/api/create-listing",
            headers=headers,
            data=listing_data,
            files=files
        )

    def update_listing(self, listing_id, token, listing_data):
        headers = {
            "Authorization": f"Bearer {token}"
        }

        multipart_data = {
            key: (None, str(value))
            for key, value in listing_data.items()
        }

        return requests.patch(
            f"{BASE_URL}/api/update-offer/{listing_id}",
            headers=headers,
            files=multipart_data
        )

    def delete_listing(self, listing_id, token):
        headers = {
            "Authorization": f"Bearer {token}"
        }

        return requests.delete(
            f"{BASE_URL}/api/listings/{listing_id}",
            headers=headers
        )