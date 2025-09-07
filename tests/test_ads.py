import pytest

from utils.data import AD_DATA
from utils.helpers import create_ad

class TestAds:
    def test_create_ad(self, auth_token):
        response = create_ad(auth_token, AD_DATA)
        assert response.status_code == 201
        assert "id" in response.json()