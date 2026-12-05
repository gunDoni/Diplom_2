import allure
import pytest
import requests

from conftest import ORDERS_URL
from helpers.order_data import (
    VALID_INGREDIENT_IDS,
    INVALID_INGREDIENT_IDS
)


class TestOrders:

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization(self, registered_user):

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": VALID_INGREDIENT_IDS[:2]},
            headers={
                "Authorization": registered_user["access_token"]
            },
            timeout=10
        )

        assert response.status_code == 200

        response_data = response.json()

        assert response_data["success"] is True
        assert response_data["order"]["number"]

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization(self):

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": VALID_INGREDIENT_IDS[:2]},
            timeout=10
        )

        assert response.status_code == 200

        response_data = response.json()

        assert response_data["success"] is True
        assert response_data["order"]["number"]

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, registered_user):

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": VALID_INGREDIENT_IDS},
            headers={
                "Authorization": registered_user["access_token"]
            },
            timeout=10
        )

        assert response.status_code == 200

        response_data = response.json()

        assert response_data["success"] is True
        assert response_data["order"]["number"]

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": []},
            headers={
                "Authorization": registered_user["access_token"]
            },
            timeout=10
        )

        assert response.status_code == 400

        response_data = response.json()

        assert response_data["success"] is False
        assert response_data["message"] == "Ingredient ids must be provided"

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self, registered_user):

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": INVALID_INGREDIENT_IDS},
            headers={
                "Authorization": registered_user["access_token"]
            },
            timeout=10
        )

        assert response.status_code == 500
