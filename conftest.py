import pytest
import requests

from constants import REGISTER_URL, USER_URL
from helpers.user_data import generate_user_data


@pytest.fixture
def registered_user():
    """Создаёт пользователя и удаляет его после теста."""

    user_data = generate_user_data()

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
    