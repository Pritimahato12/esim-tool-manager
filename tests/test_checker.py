
from modules import tool_checker


def test_check_tools_detects_installed_tools(monkeypatch):
    """Verify that installed tools are detected correctly."""

    fake_tools = [
        {
            "name": "Python",
            "command": "python3",
            "package": "python3"
        },
        {
            "name": "Git",
            "command": "git",
            "package": "git"
        }
    ]

    monkeypatch.setattr(tool_checker, "load_tools", lambda: fake_tools)

    monkeypatch.setattr(
        tool_checker.shutil,
        "which",
        lambda command: f"/usr/bin/{command}"
    )

    results = tool_checker.check_tools()

    assert len(results) == 2
    assert results[0]["status"] == "Installed"
    assert results[1]["status"] == "Installed"


def test_check_tools_detects_missing_tool(monkeypatch):
    """Verify that missing tools are detected correctly."""

    fake_tools = [
        {
            "name": "Ngspice",
            "command": "ngspice",
            "package": "ngspice"
        }
    ]

    monkeypatch.setattr(tool_checker, "load_tools", lambda: fake_tools)

    monkeypatch.setattr(
        tool_checker.shutil,
        "which",
        lambda command: None
    )

    results = tool_checker.check_tools()

    assert results[0]["status"] == "Missing"
    assert results[0]["path"] is None


def test_check_tools_returns_correct_path(monkeypatch):
    """Verify that the detected executable path is returned."""

    fake_tools = [
        {
            "name": "Git",
            "command": "git",
            "package": "git"
        }
    ]

    expected_path = "/usr/bin/git"

    monkeypatch.setattr(tool_checker, "load_tools", lambda: fake_tools)

    monkeypatch.setattr(
        tool_checker.shutil,
        "which",
        lambda command: expected_path
    )

    results = tool_checker.check_tools()

    assert results[0]["path"] == expected_path
