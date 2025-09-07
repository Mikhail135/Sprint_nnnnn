import pytest
from utils.data import generate_email, REGISTRATION_DATA
from utils.helpers import register_user


class TestRegistration:
    def test_successful_registration(self):
        email = generate_email()
        response = register_user(email, REGISTRATION_DATA)

        assert response.status_code == 201, f"Фактический статус: {response.status_code}"
        response_json = response.json()

        required_fields = ["id", "email", "name"]
        for field in required_fields:
            assert field in response_json, f"Отсутствует поле {field}"

    def test_duplicate_registration(self, new_user):
        response = register_user(new_user["email"], REGISTRATION_DATA)
        assert response.status_code == 409, "Ожидалась ошибка конфликта"
        assert "message" in response.json(), "Нет сообщения об ошибке"
