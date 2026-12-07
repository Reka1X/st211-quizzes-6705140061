import pytest


@pytest.mark.xfail(reason="Known bug #123, fix pending")
def test_known_broken_feature():
    assert 1 == 2


def test_actually_works_now():
    assert 1 == 1
