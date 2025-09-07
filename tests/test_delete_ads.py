import pytest
import requests
from utils.helpers import BASE_URL

class TestDeleteAds:
    def test_successful_delete(self, auth_token, created_ad):
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = requests.delete(
            f"{BASE_URL}/ads/{created_ad}",
            headers=headers
        )
        assert response.status_code == 204
        check_response = requests.get(f"{BASE_URL}/ads/{created_ad}")
        assert check_response.status_code == 404