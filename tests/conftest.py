import pytest
from utils.data import generate_email, REGISTRATION_DATA
from utils.helpers import register_user, login_user

@pytest.fixture
def new_user():
    email = generate_email()
    try:
        response = register_user(email, REGISTRATION_DATA)
        response.raise_for_status()
        user_data = response.json()
        return {
            "email": email,
            **REGISTRATION_DATA,
            "id": user_data["id"]
        }
    except Exception as e:
        pytest.fail(f"Ошибка создания пользователя: {str(e)}")

@pytest.fixture
def auth_token(new_user):
    try:
        response = login_user(new_user["email"], new_user["password"])
        response.raise_for_status()
        return response.json()["token"]
    except Exception as e:
        pytest.fail(f"Ошибка авторизации: {str(e)}")
