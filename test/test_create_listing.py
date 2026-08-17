from data import (
    LISTING_DATA,
    TEST_IMAGE_BYTES,
    TEST_IMAGE_NAME,
    TEST_IMAGE_TYPE
)


class TestCreateListing:
    def test_create_listing(self, api_client, authorized_user):
        response = api_client.create_listing(
            authorized_user["token"],
            LISTING_DATA,
            TEST_IMAGE_NAME,
            TEST_IMAGE_BYTES,
            TEST_IMAGE_TYPE
        )

        response_body = response.json()

        assert response.status_code == 201
        assert response_body["name"] == LISTING_DATA["name"]
        assert response_body["category"] == LISTING_DATA["category"]
        assert response_body["condition"] == LISTING_DATA["condition"]
        assert response_body["city"] == LISTING_DATA["city"]
        assert response_body["description"] == LISTING_DATA["description"]
        assert response_body["price"] == int(LISTING_DATA["price"])
        assert response_body["owner"] == authorized_user["user_id"]