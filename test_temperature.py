import pytest

from temperature import celsius_to_fahrenheit


@pytest.mark.parametrize(
    "celsius, fahrenheit",
    [(0, 32.0), (100, 212.0), (-40, -40.0)],
)
def test_reference_points(celsius, fahrenheit):
    assert celsius_to_fahrenheit(celsius) == fahrenheit


def test_fractional_input():
    assert celsius_to_fahrenheit(36.6) == pytest.approx(97.88)
