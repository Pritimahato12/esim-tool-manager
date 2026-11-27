
from modules import version_checker


def test_get_tool_versions(monkeypatch):
    """Verify that tool versions are retrieved correctly."""

    fake_tools = [
        {
            "name": "Python",
            "version_command": "python3 --version"
        },
        {
            "name": "Git",
            "version_command": "git --version"
        }
    ]

    fake_outputs = [
        "Python 3.14.4\n",
        "git version 2.53.0\n"
    ]

    monkeypatch.setattr(
        version_checker,
        "load_tools",
        lambda: fake_tools
    )

    def fake_run(*args, **kwargs):
        command = args[0]

        if "python3" in command:
            output = fake_outputs[0]
        else:
            output = fake_outputs[1]

        return type(
            "FakeResult",
            (),
            {"stdout": output, "returncode": 0}
        )()

    monkeypatch.setattr(
        version_checker.subprocess,
        "run",
        fake_run
    )

    results = version_checker.get_tool_versions()

    assert len(results) == 2
    assert results[0]["name"] == "Python"
    assert results[1]["name"] == "Git"
    assert "3.14.4" in results[0]["version"]
    assert "2.53.0" in results[1]["version"]
