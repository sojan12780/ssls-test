import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def convert(celsius):
    # Imported here so that each test fails on its own while the module is missing.
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from temperature import celsius_to_fahrenheit

    return celsius_to_fahrenheit(celsius)


def test_import_is_silent_and_reads_no_input():
    assert (ROOT / "temperature.py").is_file()
    # input() on an empty stdin raises EOFError; unread data must stay unread.
    code = (
        "import sys\n"
        "from temperature import celsius_to_fahrenheit\n"
        "sys.stdout.write(sys.stdin.read())\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=ROOT,
        input="untouched",
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout == "untouched"
    assert result.stderr == ""


def test_freezing_point_returns_float():
    result = convert(0)
    assert result == 32.0
    assert isinstance(result, float)


def test_boiling_point():
    assert convert(100) == 212.0


def test_crossover_point():
    assert convert(-40) == -40.0


def test_body_temperature():
    assert convert(37) == pytest.approx(98.6)


def test_fractional_input_is_not_rounded():
    assert convert(36.6) == pytest.approx(97.88)


def test_absolute_zero():
    assert convert(-273.15) == pytest.approx(-459.67)


def test_below_absolute_zero_is_converted():
    assert convert(-300) == pytest.approx(-508.0)


@pytest.mark.parametrize("value", [None, "10"])
def test_non_numeric_input_raises_type_error(value):
    with pytest.raises(TypeError):
        convert(value)
