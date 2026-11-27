
from modules import updater


def test_update_tool_cancelled(monkeypatch):
    """Verify that the update is cancelled when the user says no."""

    monkeypatch.setattr(updater.platform, "system", lambda: "Linux")
    monkeypatch.setattr("builtins.input", lambda prompt: "n")

    result = updater.update_tool("Ngspice")

    assert result is False


def test_update_tool_unsupported_os(monkeypatch):
    """Verify that updating is rejected on unsupported operating systems."""

    monkeypatch.setattr(updater.platform, "system", lambda: "Windows")

    result = updater.update_tool("Ngspice")

    assert result is False
    
def test_update_tool_success(monkeypatch):
    """Verify that tool update succeeds using mocked commands."""

    monkeypatch.setattr("builtins.input", lambda prompt: "y")

    def fake_run(*args, **kwargs):
        return type("MockResult", (), {"returncode": 0})()

    monkeypatch.setattr(
        updater.subprocess,
        "run",
        fake_run
    )

    result = updater.update_tool("Ngspice")

    assert result is True


def test_update_tool_apt_update_failure(monkeypatch):
    """Verify that updater stops if apt update fails."""

    monkeypatch.setattr("modules.updater.platform.system", lambda: "Linux")
    monkeypatch.setattr("builtins.input", lambda prompt: "y")

    calls = []

    def fake_run(command, check=False):
        calls.append(command)

        raise updater.subprocess.CalledProcessError(
            returncode=1,
            cmd=command
        )

    monkeypatch.setattr("modules.updater.subprocess.run", fake_run)

    result = updater.update_tool("Ngspice")

    assert result is False
    assert len(calls) == 1
    assert calls[0] == ["sudo", "apt-get", "update"]