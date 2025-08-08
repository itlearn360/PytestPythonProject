import pytest

@pytest.mark.skip(reason="Login not implemented")
def test_login():
    assert True

@pytest.mark.skipif(3 > 2, reason="Condition met, skipping")
def test_dashboard():
    assert True

@pytest.mark.xfail(reason="Known bug")
def test_payment_flow():
    assert 1 == 2