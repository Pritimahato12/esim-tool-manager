import json
import importlib.util
import importlib.metadata
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_ROOT / "config" / "tools.json"


def load_python_dependencies():
    """Load Python dependencies from the configuration file."""

    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        config = json.load(file)

    return config.get("python_dependencies", [])


def check_python_dependencies():
    """Check whether configured Python dependencies are installed."""

    dependencies = load_python_dependencies()
    results = []

    for dependency in dependencies:
        module_name = dependency["module"]
        dependency_name = dependency["name"]

        try:
            module_spec = importlib.util.find_spec(module_name)

            if module_spec is not None:
                try:
                    version = importlib.metadata.version(module_name)
                except importlib.metadata.PackageNotFoundError:
                    version = "Version unavailable"

                status = "Installed"

            else:
                status = "Missing"
                version = "N/A"

        except (ImportError, ValueError):
            status = "Missing"
            version = "N/A"

        results.append({
            "name": dependency_name,
            "module": module_name,
            "status": status,
            "version": version
        })

    return results