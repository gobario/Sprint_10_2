from data import UPDATED_DESCRIPTION


class TestEditListing:
    def test_edit_own_listing(self, api_client, created_listing):
        listing = created_listing["listing"]

        updated_data = {
            "name": listing["name"],
            "category": listing["category"],
            "condition": listing["condition"],
            "city": listing["city"],
            "description": UPDATED_DESCRIPTION,
            "price": str(listing["price"]),
            "img1": listing["img1"],
            "img2": "null",
            "img3": "null"
        }

        response = api_client.update_listing(
            listing["id"],
            created_listing["token"],
            updated_data
        )

        response_body = response.json()

        assert response.status_code == 200
        assert response_body["description"] == UPDATED_DESCRIPTION
        assert response_body["id"] == listing["id"]

    def test_edit_another_users_listing(
        self,
        api_client,
        created_listing,
        second_authorized_user
    ):
        listing = created_listing["listing"]

        updated_data = {
            "name": listing["name"],
            "category": listing["category"],
            "condition": listing["condition"],
            "city": listing["city"],
            "description": UPDATED_DESCRIPTION,
            "price": str(listing["price"]),
            "img1": listing["img1"],
            "img2": "null",
            "img3": "null"
        }

        response = api_client.update_listing(
            listing["id"],
            second_authorized_user["token"],
            updated_data
        )

        response_body = response.json()

        assert response.status_code == 401
        assert (
            response_body["message"]
            == "Оффер не найден или у вас нет прав на его редактирование"
        )