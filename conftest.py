import pytest
import requests

from constants import REGISTER_URL, USER_URL
from helpers.user_data import generate_user_data


@pytest.fixture
def users_to_delete():
    """Удаляет всех пользователей, зарегистрированных в тестах."""

    access_tokens = []

    yield access_tokens

    for access_token in access_tokens:
        if access_token:
            requests.delete(
                USER_URL,
                headers={"Authorization": access_token},
                timeout=10
            )


@pytest.fixture
def registered_user(users_to_delete):
    """Создаёт пользователя и передаёт его данные тесту."""

    user_data = generate_user_data()

    response = requests.post(
        REGISTER_URL,
        json=user_data,
        timeout=10
    )

    response_data = response.json()
    access_token = response_data.get("accessToken")

    users_to_delete.append(access_token)

    yield {
        "data": user_data,
        "response": response_data,
        "status_code": response.status_code,
        "response_text": response.text,
        "access_token": access_token
    }