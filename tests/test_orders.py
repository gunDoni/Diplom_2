import allure

from constants import ORDERS_URL
from helpers.order_data import (
    VALID_INGREDIENT_IDS,
    INVALID_INGREDIENT_IDS
)
from helpers.order_api import (
    create_order_with_authorization,
    create_order_without_authorization,
    create_order_with_ingredients,
    create_order_without_ingredients,
    create_order_with_invalid_ingredient_hash
)


class TestOrders:

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization(self, registered_user):
        assert registered_user["status_code"] == 200, (
            f"Не удалось зарегистрировать пользователя: "
            f"{registered_user['response_text']}"
        )

        response = create_order_with_authorization(
            ORDERS_URL,
            VALID_INGREDIENT_IDS[:2],
            registered_user["access_token"]
        )

        assert response.status_code == 200

        response_data = response.json()

        assert response_data["success"] is True
        assert response_data["order"]["number"]

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization(self):

        response = create_order_without_authorization(
            ORDERS_URL,
            VALID_INGREDIENT_IDS[:2]
        )

        assert response.status_code == 200

        response_data = response.json()

        assert response_data["success"] is True
        assert response_data["order"]["number"]

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, registered_user):
        assert registered_user["status_code"] == 200, (
            f"Не удалось зарегистрировать пользователя: "
            f"{registered_user['response_text']}"
        )

        response = create_order_with_ingredients(
            ORDERS_URL,
            VALID_INGREDIENT_IDS,
            registered_user["access_token"]
        )

        assert response.status_code == 200

        response_data = response.json()

        assert response_data["success"] is True
        assert response_data["order"]["number"]

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):
        assert registered_user["status_code"] == 200, (
            f"Не удалось зарегистрировать пользователя: "
            f"{registered_user['response_text']}"
        )

        response = create_order_without_ingredients(
            ORDERS_URL,
            registered_user["access_token"]
        )

        assert response.status_code == 400

        response_data = response.json()

        assert response_data["success"] is False
        assert response_data["message"] == "Ingredient ids must be provided"

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self, registered_user):
        assert registered_user["status_code"] == 200, (
            f"Не удалось зарегистрировать пользователя: "
            f"{registered_user['response_text']}"
        )
        response = create_order_with_invalid_ingredient_hash(
            ORDERS_URL,
            INVALID_INGREDIENT_IDS,
            registered_user["access_token"]
        )

        assert response.status_code == 500
