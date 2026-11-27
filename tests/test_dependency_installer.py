
from modules import dependency_installer


def test_install_dependency_cancelled(monkeypatch):
    """Verify that dependency installation is cancelled."""

    monkeypatch.setattr("builtins.input", lambda prompt: "n")

    result = dependency_installer.install_python_dependency("numpy")

    assert result is False


def test_install_dependency_success(monkeypatch):
    """Verify that dependency installation succeeds using a mock."""

    monkeypatch.setattr("builtins.input", lambda prompt: "y")

    def fake_run(*args, **kwargs):
        return None

    monkeypatch.setattr(
        dependency_installer.subprocess,
        "run",
        fake_run
    )

    result = dependency_installer.install_python_dependency("numpy")

    assert result is True


def test_install_dependency_invalid(monkeypatch):
    """Verify that an unconfigured dependency is rejected."""

    result = dependency_installer.install_python_dependency("unknown_package")

    assert result is False
