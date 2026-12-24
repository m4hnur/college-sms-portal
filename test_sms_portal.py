import pytest
from sms_portal import authenticate, calculate_summary, find_student, load_records


def test_authenticate_valid_and_invalid():
    assert authenticate("admin", "admin123") is True
    assert authenticate("staff", "wrongpass") is False


def test_load_records_and_summary_normal():
    records = load_records("grades_2026.csv")
    summary = calculate_summary(records)
    assert summary["total"] == 6
    assert summary["average"] == 63.83
    assert summary["highest"] == 91.0
    assert summary["lowest"] == 31.0
    assert summary["passed"] == 4
    assert summary["failed"] == 2


def test_find_student_normal_and_missing():
    records = load_records("grades_2026.csv")
    student = find_student(records, "D201")
    assert student is not None
    assert student["full_name"] == "Hana Siddiqui"
    assert student["result"] == "Pass"
    assert find_student(records, "D999") is None


def test_boundary_empty_list():
    summary = calculate_summary([])
    assert summary["total"] == 0
    assert summary["average"] == 0.0


def test_invalid_missing_file_raises_error():
    with pytest.raises(FileNotFoundError):
        load_records("does_not_exist.csv")
