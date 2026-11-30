import pytest

from nisar_cv.__main__ import stack_id


def test_3_digit_stack_id():
    assert stack_id("047_A_022") == (47, "ASCENDING", 22)


def test_2_digit_stack_id():
    assert stack_id("47_A_22") == (47, "ASCENDING", 22)


def test_invalid_4_digit_relative_orbit():
    with pytest.raises(ValueError):
        stack_id("0047_A_22")


def test_invalid_4_digit_frame_number():
    with pytest.raises(ValueError):
        stack_id("47_A_0022")


def test_descending_stack_id():
    assert stack_id("47_D_22") == (47, "DESCENDING", 22)


def test_invalid_relative_orbit():
    with pytest.raises(ValueError):
        stack_id("000_A_22")


def test_invalid_frame_number():
    with pytest.raises(ValueError):
        stack_id("047_A_0")


def test_invalid_direction():
    with pytest.raises(ValueError):
        stack_id("47_B_22")


def test_non_numeric_relative_orbit():
    with pytest.raises(ValueError):
        stack_id("ZERO_A_22")


def test_non_numeric_frame_number():
    with pytest.raises(ValueError):
        stack_id("001_A_ZERO")
