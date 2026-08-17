import pytest

from api_client import ApiClient
from data import (
    DEFAULT_PASSWORD,
    LISTING_DATA,
    TEST_IMAGE_BYTES,
    TEST_IMAGE_NAME,
    TEST_IMAGE_TYPE
)
from helpers import generate_email


@pytest.fixture
def api_client():
    return ApiClient()


@pytest.fixture
def registered_user(api_client):
    email = generate_email()

    api_client.register_user(
        email,
        DEFAULT_PASSWORD
    )

    return {
        "email": email,
        "password": DEFAULT_PASSWORD
    }


@pytest.fixture
def authorized_user(api_client):
    email = generate_email()

    response = api_client.register_user(
        email,
        DEFAULT_PASSWORD
    )

    response_body = response.json()

    return {
        "email": email,
        "password": DEFAULT_PASSWORD,
        "token": response_body["access_token"]["access_token"],
        "user_id": response_body["user"]["id"]
    }


@pytest.fixture
def second_authorized_user(api_client):
    email = generate_email()

    response = api_client.register_user(
        email,
        DEFAULT_PASSWORD
    )

    response_body = response.json()

    return {
        "email": email,
        "password": DEFAULT_PASSWORD,
        "token": response_body["access_token"]["access_token"],
        "user_id": response_body["user"]["id"]
    }


@pytest.fixture
def created_listing(api_client, authorized_user):
    response = api_client.create_listing(
        authorized_user["token"],
        LISTING_DATA,
        TEST_IMAGE_NAME,
        TEST_IMAGE_BYTES,
        TEST_IMAGE_TYPE
    )

    response_body = response.json()

    return {
        "listing": response_body,
        "token": authorized_user["token"],
        "user_id": authorized_user["user_id"]
    }