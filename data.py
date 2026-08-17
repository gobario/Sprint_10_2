import base64


BASE_URL = "https://qa-desk.education-services.ru"

DEFAULT_PASSWORD = "123456"

LISTING_DATA = {
    "name": "Тестовое объявление",
    "category": "Авто",
    "condition": "Новый",
    "city": "Москва",
    "description": "Тестовое описание",
    "price": "15000"
}

UPDATED_DESCRIPTION = "Изменённое тестовое описание"

TEST_IMAGE_NAME = "test_image.png"
TEST_IMAGE_TYPE = "image/png"

TEST_IMAGE_BYTES = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwC"
    "AAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
)