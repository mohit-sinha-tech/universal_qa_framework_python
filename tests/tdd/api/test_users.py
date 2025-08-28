import pytest
from automation.api.client import ApiClient

@pytest.mark.api
@pytest.mark.smoke
def test_list_users():
    api = ApiClient("https://reqres.in/api")
    resp = api.get("/users?page=1")
    data = resp.json()
    assert "data" in data and isinstance(data["data"], list)
