import json
import pytest
from pathlib import Path


def load_cases():
    json_path = Path(__file__).parent / "test_cases.json"

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return [(case["input"], case["output"]) for case in data]


@pytest.mark.parametrize("text, expected", load_cases())
def test_uppercase(text, expected):
    assert text.upper() == expected