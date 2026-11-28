
import pytest
import requests

from helpers.user_data import generate_user_data


BASE_URL = "https://stellarburgers.education-services.ru/api"

REGISTER_URL = f"{BASE_URL}/auth/register"
LOGIN_URL = f"{BASE_URL}/auth/login"
USER_URL = f"{BASE_URL}/auth/user"
ORDERS_URL = f"{BASE_URL}/orders"


@pytest.fixture
def user_data():
    """Подготавливает уникальные данные пользователя."""
    return generate_user_data()


@pytest.fixture
def registered_user(user_data):
    """Создаёт пользователя и удаляет его после теста."""

    response = requests.post(
        REGISTER_URL,
        json=user_data,
        timeout=10
    )

    assert response.status_code == 200, (
        f"Не удалось зарегистрировать пользователя: {response.text}"
    )

    response_data = response.json()
    access_token = response_data["accessToken"]

    yield {
        "data": user_data,
        "response": response_data,
        "access_token": access_token
    }

    requests.delete(
        USER_URL,
        headers={"Authorization": access_token},
        timeout=10
    )
