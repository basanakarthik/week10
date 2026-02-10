import pytest
import time
from my_advanced_lib.core.decorators import retry, Cache, timer, RetryError


# ---------------- RETRY TESTS ----------------

def test_retry_success():
    calls = {"count": 0}

    @retry(max_attempts=3)
    def sample():
        calls["count"] += 1
        return "ok"

    assert sample() == "ok"
    assert calls["count"] == 1


def test_retry_failure():
    @retry(max_attempts=2, delay=0)
    def fail():
        raise ValueError("error")

    with pytest.raises(RetryError):
        fail()


# ---------------- CACHE TESTS ----------------

def test_cache_hit():
    cache = Cache(ttl=10)
    calls = {"count": 0}

    @cache
    def add(a, b):
        calls["count"] += 1
        return a + b

    assert add(1, 2) == 3
    assert add(1, 2) == 3

    # should only execute once
    assert calls["count"] == 1


def test_cache_expiration():
    cache = Cache(ttl=1)

    @cache
    def multiply(x):
        return x * 2

    assert multiply(2) == 4
    time.sleep(1.1)

    # cache expired → runs again
    assert multiply(2) == 4


# ---------------- TIMER TEST ----------------

def test_timer_decorator(caplog):

    @timer
    def slow():
        time.sleep(0.01)
        return "done"

    result = slow()

    assert result == "done"
