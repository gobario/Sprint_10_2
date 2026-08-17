class TestDeleteListing:
    def test_delete_listing(self, api_client, created_listing):
        listing_id = created_listing["listing"]["id"]
        token = created_listing["token"]

        response = api_client.delete_listing(
            listing_id,
            token
        )

        response_body = response.json()

        assert response.status_code == 200
        assert response_body["message"] == "Объявление удалено успешно"