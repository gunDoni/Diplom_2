import allure
import requests


@allure.step("Отправить запрос на создание заказа с авторизацией")
def create_order_with_authorization(orders_url, ingredient_ids, access_token):
    return requests.post(
        orders_url,
        json={"ingredients": ingredient_ids},
        headers={"Authorization": access_token},
        timeout=10
    )


@allure.step("Отправить запрос на создание заказа без авторизации")
def create_order_without_authorization(orders_url, ingredient_ids):
    return requests.post(
        orders_url,
        json={"ingredients": ingredient_ids},
        timeout=10
    )


@allure.step("Отправить запрос на создание заказа с ингредиентами")
def create_order_with_ingredients(orders_url, ingredient_ids, access_token):
    return requests.post(
        orders_url,
        json={"ingredients": ingredient_ids},
        headers={"Authorization": access_token},
        timeout=10
    )


@allure.step("Отправить запрос на создание заказа без ингредиентов")
def create_order_without_ingredients(orders_url, access_token):
    return requests.post(
        orders_url,
        json={"ingredients": []},
        headers={"Authorization": access_token},
        timeout=10
    )


@allure.step("Отправить запрос на создание заказа с неверным хешем ингредиента")
def create_order_with_invalid_ingredient_hash(
    orders_url, ingredient_ids, access_token
):
    return requests.post(
        orders_url,
        json={"ingredients": ingredient_ids},
        headers={"Authorization": access_token},
        timeout=10
    )
