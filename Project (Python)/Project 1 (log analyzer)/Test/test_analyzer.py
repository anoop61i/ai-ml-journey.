
from Src.log_analyzer import pat, count_errors


def test_dates():
    dates, errors, emails = pat("2026-12-01 ERROR DatabaseError")
    assert dates == ["2026-12-01"]


def test_errors():
    dates, errors, emails = pat("2026-12-01 ERROR DatabaseError")
    assert errors == ["DatabaseError"]


def test_emails():
    dates, errors, emails = pat("Contact admin@example.com")
    assert emails == ["admin@example.com"]


def test_count_errors():
    errors = ["DatabaseError", "NetworkError", "DatabaseError"]
    result = count_errors(errors)

    assert result["DatabaseError"] == 2
    assert result["NetworkError"] == 1


def test_empty_errors():
    result = count_errors([])
    assert result == {}
