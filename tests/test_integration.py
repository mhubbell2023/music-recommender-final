
from src.main import main


def test_application_returns_reliable_recommendations(capsys):
    main()
    output = capsys.readouterr().out

    assert "High-Energy Pop" in output
    assert "Sunrise City" in output
    assert "Reliability: High" in output


def test_application_warns_about_insufficient_matches(capsys):
    main()
    output = capsys.readouterr().out

    assert "Only 2 of 5 requested recommendations" in output
    assert "Some recommendations only partially match" in output


def test_application_handles_unsupported_preferences(capsys):
    main()
    output = capsys.readouterr().out

    section = output.split(
        "Unsupported Preferences"
    )[1].split("Invalid Energy")[0]

    assert "Recommendations returned: 0" in section
    assert "Weak matches rejected: 18" in section
    assert "No reliable recommendations found" in section


def test_application_handles_invalid_input(capsys):
    main()
    output = capsys.readouterr().out

    assert "Invalid Energy — Validation Error" in output
    assert "Energy must be between 0 and 1" in output