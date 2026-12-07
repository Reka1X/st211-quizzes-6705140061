import pytest
from weather import get_temperature, describe_weather


def test_get_temperature():
    temp = get_temperature()
    assert -10 <= temp <= 40


@pytest.mark.parametrize(
    "temp, expected",
    [
        (-10, "freezing!"),
        (-1, "freezing!"),
        (0, "cold."),
        (14, "cold."),
        (15, "pleasant."),
        (24, "pleasant."),
        (25, "hot!"),
        (40, "hot!"),
    ],
)
def test_describe_weather(monkeypatch, temp, expected):
    monkeypatch.setattr("weather.get_temperature", lambda: temp)
    assert describe_weather() == expected