
import platform
import subprocess

from modules.tool_checker import load_tools
from modules.logger import get_logger

logger = get_logger()


def install_tool(tool_name):
    """Install a configured tool using apt on Ubuntu/Debian."""

    logger.info("System tool installation requested for %s.", tool_name)

    if platform.system() != "Linux":
        logger.warning("Installation is unsupported on this operating system.")
        print("Installation is currently supported only on Linux.")
        return False

    tools = load_tools()

    tool = next(
        (item for item in tools if item["name"].lower() == tool_name.lower()),
        None
    )

    if tool is None:
        logger.warning("Tool %s is not configured.", tool_name)
        print(f"Tool '{tool_name}' is not configured.")
        return False

    package = tool["package"]

    # Allow only the packages configured for this project.
    allowed_packages = {"python3", "git", "ngspice", "kicad"}

    if package not in allowed_packages:
        logger.warning("Package %s is not allowed.", package)
        print("Package is not allowed for installation.")
        return False

    print(f"\nPreparing to install {tool['name']}.")
    print(f"Package: {package}")

    confirmation = input("Do you want to continue? (y/n): ").strip().lower()

    if confirmation != "y":
        logger.info("Installation cancelled for %s.", tool_name)
        print("Installation cancelled.")
        return False

    try:
        print("\nUpdating package lists...")

        logger.info("Refreshing APT package information.")

        update_result = subprocess.run(
            ["sudo", "apt-get", "update"],
            check=False
        )

        if update_result.returncode != 0:
            logger.error("APT package list update failed.")
            print("Package list update failed.")
            return False

        print(f"\nInstalling {package}...")

        logger.info("Installing system package %s.", package)

        install_result = subprocess.run(
            ["sudo", "apt-get", "install", "-y", package],
            check=False
        )

        if install_result.returncode == 0:
            logger.info("%s installed successfully.", tool_name)
            print(f"\n{tool['name']} installed successfully!")
            return True

        logger.error("Installation failed for %s.", tool_name)
        print(f"\nInstallation failed for {tool['name']}.")
        return False

    except FileNotFoundError:
        logger.error("apt-get or sudo was not found.")
        print("apt-get or sudo was not found.")
        return False

    except Exception as error:
        logger.exception("Unexpected installation error for %s.", tool_name)
        print(f"Unexpected error: {error}")
        return False
