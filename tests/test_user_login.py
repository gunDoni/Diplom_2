
import allure
import requests

from constants import LOGIN_URL


@allure.feature("Авторизация пользователя")
@allure.title("Успешный вход под существующим пользователем")
def test_login_existing_user(registered_user):
    assert registered_user["status_code"] == 200, (
        f"Не удалось зарегистрировать пользователя: "
        f"{registered_user['response_text']}"
    )

    user_data = registered_user["data"]

    response = requests.post(
        LOGIN_URL,
        json={
            "email": user_data["email"],
            "password": user_data["password"]
        },
        timeout=10
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["success"] is True
    assert response_data["user"]["email"] == user_data["email"]
    assert response_data["user"]["name"] == user_data["name"]
    assert response_data["accessToken"]
    assert response_data["refreshToken"]


@allure.feature("Авторизация пользователя")
@allure.title("Вход с неверным email")
def test_login_with_incorrect_email(registered_user):
    assert registered_user["status_code"] == 200, (
        f"Не удалось зарегистрировать пользователя: "
        f"{registered_user['response_text']}"
    )

    user_data = registered_user["data"].copy()
    user_data["email"] = f"wrong_{user_data['email']}"

    response = requests.post(
        LOGIN_URL,
        json={
            "email": user_data["email"],
            "password": user_data["password"]
        },
        timeout=10
    )

    assert response.status_code == 401

    response_data = response.json()

    assert response_data["success"] is False
    assert response_data["message"] == "email or password are incorrect"


@allure.feature("Авторизация пользователя")
@allure.title("Вход с неверным паролем")
def test_login_with_incorrect_password(registered_user):
    assert registered_user["status_code"] == 200, (
        f"Не удалось зарегистрировать пользователя: "
        f"{registered_user['response_text']}"
    )
    user_data = registered_user["data"].copy()
    user_data["password"] = "WrongPassword123!"

    response = requests.post(
        LOGIN_URL,
        json={
            "email": user_data["email"],
            "password": user_data["password"]
        },
        timeout=10
    )

    assert response.status_code == 401

    response_data = response.json()

    assert response_data["success"] is False
    assert response_data["message"] == "email or password are incorrect"
