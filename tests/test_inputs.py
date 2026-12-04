import pytest

from nisar_cv.__main__ import get_unique_products, granule_priority, stack_id


def test_granule_priority():
    granule = "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261125T104050_20261125T104120_P05036_N_F_J_001"
    assert granule_priority(granule) == "3_5036"

    granule = "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261128T104050_20261128T104120_P05037_N_F_J_001"
    assert granule_priority(granule) == "3_5037"

    granule = "NISAR_L2_OD_GCOV_036_119_A_023_2005_DHDH_M_20261124T104050_20261124T104120_P05036_N_F_J_001"
    assert granule_priority(granule) == "1_5036"

    granule = "NISAR_L2_UR_GCOV_036_119_A_023_2005_DHDH_M_20261127T104050_20261127T104120_P01234_N_F_J_001"
    assert granule_priority(granule) == "2_1234"


def test_get_unique_products():
    granule_names = [
        "NISAR_L2_OD_GCOV_036_119_A_023_2005_DHDH_M_20261124T104050_20261124T104120_P05036_N_F_J_001",
        "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261125T104050_20261125T104120_P05036_N_F_J_001",
        "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261125T104050_20261125T104120_P05037_N_F_J_001",
        "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261126T104050_20261126T104120_P05036_N_F_J_001",
        "NISAR_L2_UR_GCOV_036_119_A_023_2005_DHDH_M_20261126T104050_20261126T104120_P05037_N_F_J_001",
        "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261126T104050_20261126T104120_P05037_N_F_J_001",
        "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261127T104050_20261127T104123_P05037_N_F_J_001",
        "NISAR_L2_UR_GCOV_036_119_A_023_2005_DHDH_M_20261127T104050_20261127T104120_P05038_N_F_J_001",
        "NISAR_L2_UR_GCOV_036_119_A_023_2005_DHDH_M_20261128T104050_20261128T104120_P05037_N_F_J_001",
        "NISAR_L2_UR_GCOV_036_119_A_023_2005_DHDH_M_20261128T104050_20261128T104120_P05038_N_F_J_001",
        "NISAR_L2_OD_GCOV_036_119_A_023_2005_DHDH_M_20261128T104050_20261128T104120_P05036_N_F_J_001",
    ]
    assert get_unique_products(granule_names) == [
        "NISAR_L2_OD_GCOV_036_119_A_023_2005_DHDH_M_20261124T104050_20261124T104120_P05036_N_F_J_001",
        "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261125T104050_20261125T104120_P05037_N_F_J_001",
        "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261126T104050_20261126T104120_P05037_N_F_J_001",
        "NISAR_L2_PR_GCOV_036_119_A_023_2005_DHDH_M_20261127T104050_20261127T104123_P05037_N_F_J_001",
        "NISAR_L2_UR_GCOV_036_119_A_023_2005_DHDH_M_20261128T104050_20261128T104120_P05038_N_F_J_001",
    ]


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
