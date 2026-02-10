
from my_advanced_lib.core.generators import fibonacci_generator


def test_fibonacci():
    gen = fibonacci_generator()
    assert next(gen) == 0
    assert next(gen) == 1
