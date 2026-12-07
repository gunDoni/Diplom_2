from uuid import uuid4


def generate_user_data():
    """Генерирует уникальные данные пользователя."""
    unique_id = uuid4().hex

    return {
        "email": f"qa_{unique_id}@yandex.ru",
        "password": "TestPassword123!",
        "name": "Test User"
    }
