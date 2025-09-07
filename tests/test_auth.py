import pytest
from utils.helpers import login_user

class TestAuth:
    def test_successful_login(self, new_user):
        response = login_user(new_user["email"], new_user["password"])
        assert response.status_code == 200
        assert "token" in response.json()

    def test_invalid_password(self, new_user):
        response = login_user(new_user["email"], "wrong_password")
        assert response.status_code == 401