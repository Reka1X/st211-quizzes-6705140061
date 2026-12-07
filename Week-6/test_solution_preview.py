
from unittest.mock import patch
from weather import describe_weather


def test_hot_weather():
    with patch("weather.get_temperature", return_value=30):
        assert describe_weather() == "hot!"


def test_freezing_weather():
    with patch("weather.get_temperature", return_value=-5):
        assert describe_weather() == "freezing!"
