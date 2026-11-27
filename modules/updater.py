import platform
import subprocess

from modules.tool_checker import load_tools, check_tools
from modules.logger import get_logger


logger = get_logger()

ALLOWED_PACKAGES = {"python3", "git", "ngspice", "kicad"}


def update_tool(tool_name):
    """Update a configured tool using the Linux APT package manager."""

    logger.info("Update process started for %s.", tool_name)

    if platform.system() != "Linux":
        print("Updates are currently supported only on Linux.")
        logger.warning("Update attempted on unsupported OS.")
        return False

    tools = load_tools()

    selected_tool = next(
        (tool for tool in tools if tool["name"].lower() == tool_name.lower()),
        None
    )

    if selected_tool is None:
        print(f"Tool '{tool_name}' is not configured.")
        logger.error("Tool %s is not configured.", tool_name)
        return False

    package = selected_tool["package"]

    if package not in ALLOWED_PACKAGES:
        print("Package is not allowed for updating.")
        logger.warning("Blocked update for package %s.", package)
        return False

    installed_tools = check_tools()

    tool_status = next(
        (tool for tool in installed_tools if tool["name"] == selected_tool["name"]),
        None
    )

    if tool_status is None or tool_status["status"] != "Installed":
        print(f"{tool_name} is not installed. Cannot update.")
        logger.warning("%s is not installed; update skipped.", tool_name)
        return False

    print(f"\nSelected tool: {tool_name}")
    print(f"Package: {package}")

    confirmation = input(
        f"Do you want to update {tool_name}? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Update cancelled.")
        logger.info("Update cancelled for %s.", tool_name)
        return False

    try:
        logger.info("Refreshing APT package information.")

        subprocess.run(
            ["sudo", "apt-get", "update"],
            check=True
        )

        logger.info("Updating package %s.", package)

        subprocess.run(
            ["sudo", "apt-get", "install", "--only-upgrade", "-y", package],
            check=True
        )

        print(f"\n{tool_name} updated successfully!")
        logger.info("%s updated successfully.", tool_name)
        return True

    except subprocess.CalledProcessError as error:
        print(f"\nUpdate failed. Exit code: {error.returncode}")
        logger.error("Update failed for %s: %s", tool_name, error)
        return False

    except Exception as error:
        print(f"\nUnexpected error: {error}")
        logger.exception("Unexpected update error for %s.", tool_name)
        return False