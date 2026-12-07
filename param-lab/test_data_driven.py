
import json
from pathlib import Path

import pytest


def load_cases():
    json_path = Path(__file__).with_name("test_cases.json")

    with json_path.open(encoding="utf-8") as f:
        data = json.load(f)

    return [
        (case["input"], case["expected"])
        for case in data
    ]


@pytest.mark.parametrize("text,expected", load_cases())
def test_uppercase(text, expected):
    assert text.upper() == expected
