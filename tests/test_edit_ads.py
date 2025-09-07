import pytest
import requests
from utils.data import AD_DATA
from utils.helpers import BASE_URL

class TestEditAds:
    def test_successful_edit(self, auth_token, created_ad):
        headers = {"Authorization": f"Bearer {auth_token}"}
        updated_data = {**AD_DATA, "title": "Updated Title"}
        response = requests.put(
            f"{BASE_URL}/ads/{created_ad}",
            json=updated_data,
            headers=headers
        )
        assert response.status_code == 200

    def test_edit_others_ad(self, auth_token):
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = requests.put(
            f"{BASE_URL}/ads/9999",  # Предполагаем, что это чужое объявление
            json={"title": "New Title"},
            headers=headers
        )
        assert response.status_code == 403