import json
import shutil
from pathlib import Path


# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the configuration file
CONFIG_FILE = PROJECT_ROOT / "config" / "tools.json"


def load_tools():
    """Load tool definitions from the JSON configuration file."""

    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        config = json.load(file)

    return config["tools"]


def check_tools():
    """Check whether configured tools are installed."""

    tools = load_tools()
    results = []

    for tool in tools:
        installed_path = shutil.which(tool["command"])

        if installed_path:
            status = "Installed"
        else:
            status = "Missing"

        results.append({
            "name": tool["name"],
            "command": tool["command"],
            "package": tool["package"],
            "status": status,
            "path": installed_path
        })

    return results