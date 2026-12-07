import pytest

@pytest.mark.parametrize("user", [
    {"name": "Bob", "age": 25},
    {"name": "Alice", "age": 30},
])
def test_user_has_name(user):
    assert "name" in user
