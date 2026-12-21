import pytest

from nisar_cv import aws


@pytest.mark.parametrize(
    "file_name,content_type",
    [
        ("NISAR_047_A_022_HHHH_20260629_20260723_CV.tif", "application/octet-stream"),
        (
            "NISAR_047_A_022_HHHH_20260629_20260723_CV_100m.tif",
            "application/octet-stream",
        ),
        (
            "NISAR_047_A_022_HHHH_20260629_20260723_NVALID.tif",
            "application/octet-stream",
        ),
        (
            "NISAR_047_A_022_HHHH_20260629_20260723_WATER.tif",
            "application/octet-stream",
        ),
        (
            "NISAR_047_A_022_HHHH_20260629_20260723_CROP_100m.tif",
            "application/octet-stream",
        ),
    ],
)
def test_get_content_type(file_name, content_type):
    assert aws.get_content_type(file_name) == content_type
