
from modules import installer


def test_install_tool_cancelled(monkeypatch):
    """Verify that installation is cancelled when the user says no."""

    fake_tools = [
        {
            "name": "Ngspice",
            "command": "ngspice",
            "package": "ngspice"
        }
    ]

    monkeypatch.setattr(installer, "load_tools", lambda: fake_tools)
    monkeypatch.setattr(installer.platform, "system", lambda: "Linux")
    monkeypatch.setattr("builtins.input", lambda prompt: "n")

    result = installer.install_tool("Ngspice")

    assert result is False


def test_install_tool_success(monkeypatch):
    """Verify that installation succeeds when mocked commands return 0."""

    fake_tools = [
        {
            "name": "Ngspice",
            "command": "ngspice",
            "package": "ngspice"
        }
    ]

    monkeypatch.setattr(installer, "load_tools", lambda: fake_tools)
    monkeypatch.setattr(installer.platform, "system", lambda: "Linux")
    monkeypatch.setattr("builtins.input", lambda prompt: "y")

    def fake_run(*args, **kwargs):
        return type("FakeResult", (), {"returncode": 0})()

    monkeypatch.setattr(installer.subprocess, "run", fake_run)

    result = installer.install_tool("Ngspice")

    assert result is True


def test_install_tool_unsupported_os(monkeypatch):
    """Verify that installation is rejected on unsupported operating systems."""

    monkeypatch.setattr(installer.platform, "system", lambda: "Windows")

    result = installer.install_tool("Ngspice")

    assert result is False


def test_install_tool_install_failure(monkeypatch):
    """Verify that installer handles package installation failure."""

    monkeypatch.setattr("modules.installer.platform.system", lambda: "Linux")
    monkeypatch.setattr("builtins.input", lambda prompt: "y")

    calls = []

    def fake_run(command, check=False):
        calls.append(command)

        class Result:
            returncode = 0 if len(calls) == 1 else 1

        return Result()

    monkeypatch.setattr("modules.installer.subprocess.run", fake_run)

    result = installer.install_tool("Ngspice")

    assert result is False
    assert len(calls) == 2