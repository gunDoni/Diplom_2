import allure
import pytest
import requests

from constants import REGISTER_URL
from helpers.user_data import generate_user_data


class TestUserRegistration:

    @allure.feature("Регистрация пользователя")
    @allure.title("Успешная регистрация уникального пользователя")
    def test_register_unique_user(self, users_to_delete):
        user_data = generate_user_data()

        response = requests.post(
            REGISTER_URL,
            json=user_data,
            timeout=10
        )

        response_data = response.json()
        access_token = response_data.get("accessToken")

        users_to_delete.append(access_token)

        assert response.status_code == 200
        assert response_data["success"] is True
        assert response_data["user"]["email"] == user_data["email"]
        assert response_data["user"]["name"] == user_data["name"]
        assert access_token
        assert response_data["refreshToken"]

    @allure.feature("Регистрация пользователя")
    @allure.title("Повторная регистрация существующего пользователя")
    def test_register_existing_user(self, registered_user):
        assert registered_user["status_code"] == 200, (
            f"Не удалось зарегистрировать пользователя: "
            f"{registered_user['response_text']}"
        )

        response = requests.post(
            REGISTER_URL,
            json=registered_user["data"],
            timeout=10
        )

        assert response.status_code == 403

        response_data = response.json()

        assert response_data["success"] is False
        assert response_data["message"] == "User already exists"

    @allure.feature("Регистрация пользователя")
    @allure.title("Регистрация без обязательного поля: {missing_field}")
    @pytest.mark.parametrize(
        "missing_field",
        ["email", "password", "name"]
    )
    def test_register_without_required_field(self, missing_field):
        user_data = generate_user_data()
        payload = user_data.copy()
        payload.pop(missing_field)

        response = requests.post(
            REGISTER_URL,
            json=payload,
            timeout=10
        )

        assert response.status_code == 403

        response_data = response.json()

        assert response_data["success"] is False
        assert (
            response_data["message"]
            == "Email, password and name are required fields"
        )