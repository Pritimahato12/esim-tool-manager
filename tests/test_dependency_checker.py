
from modules import dependency_checker


def test_check_python_dependencies_detects_installed(monkeypatch):
    """Verify that installed Python dependencies are detected."""

    fake_dependencies = [
        {
            "name": "NumPy",
            "module": "numpy"
        },
        {
            "name": "Requests",
            "module": "requests"
        }
    ]

    monkeypatch.setattr(
        dependency_checker,
        "load_python_dependencies",
        lambda: fake_dependencies
    )

    monkeypatch.setattr(
        dependency_checker.importlib.util,
        "find_spec",
        lambda module_name: object()
    )

    monkeypatch.setattr(
        dependency_checker.importlib.metadata,
        "version",
        lambda module_name: "1.0.0"
    )

    results = dependency_checker.check_python_dependencies()

    assert len(results) == 2
    assert results[0]["status"] == "Installed"
    assert results[1]["status"] == "Installed"
    assert results[0]["version"] == "1.0.0"


def test_check_python_dependencies_detects_missing(monkeypatch):
    """Verify that missing Python dependencies are detected."""

    fake_dependencies = [
        {
            "name": "FakePackage",
            "module": "fake_package"
        }
    ]

    monkeypatch.setattr(
        dependency_checker,
        "load_python_dependencies",
        lambda: fake_dependencies
    )

    monkeypatch.setattr(
        dependency_checker.importlib.util,
        "find_spec",
        lambda module_name: None
    )

    results = dependency_checker.check_python_dependencies()

    assert results[0]["status"] == "Missing"
    assert results[0]["version"] == "N/A"
