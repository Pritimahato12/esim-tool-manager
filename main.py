from modules.tool_checker import check_tools
from modules.version_checker import get_tool_versions
from modules.installer import install_tool
from modules.updater import update_tool
from modules.dependency_checker import check_python_dependencies
from modules.dependency_installer import install_python_dependency
from modules.logger import get_logger


logger = get_logger()


def display_installed_tools():
    logger.info("Checking installed tools.")

    results = check_tools()

    print("\n========== INSTALLED TOOLS ==========\n")

    for tool in results:
        print(f"Tool:   {tool['name']}")
        print(f"Status:  {tool['status']}")
        print(f"Path:    {tool['path'] or 'N/A'}")
        print("-" * 40)

        logger.info("%s status: %s", tool["name"], tool["status"])


def display_tool_versions():
    logger.info("Checking tool versions.")

    results = get_tool_versions()

    print("\n========== TOOL VERSIONS ==========\n")

    for tool in results:
        print(f"Tool:     {tool['name']}")
        print(f"Version:  {tool['version']}")
        print("-" * 40)

        logger.info("%s version: %s", tool["name"], tool["version"])


def install_missing_tools():
    results = check_tools()

    missing_tools = [
        tool for tool in results
        if tool["status"] == "Missing"
    ]

    if not missing_tools:
        print("\nAll configured tools are already installed!")
        logger.info("No missing system tools.")
        return

    print("\n========== MISSING TOOLS ==========\n")

    for index, tool in enumerate(missing_tools, start=1):
        print(f"{index}. {tool['name']}")

    print("0. Cancel")

    choice = input("\nSelect a tool to install: ").strip()

    if choice == "0":
        print("Installation cancelled.")
        logger.info("System tool installation cancelled.")
        return

    if not choice.isdigit():
        print("Invalid selection.")
        logger.warning("Invalid system tool installation selection.")
        return

    selection = int(choice)

    if selection < 1 or selection > len(missing_tools):
        print("Invalid selection.")
        logger.warning("Out-of-range system tool installation selection.")
        return

    selected_tool = missing_tools[selection - 1]

    logger.info("Installation requested for %s.", selected_tool["name"])

    install_tool(selected_tool["name"])


def update_installed_tools():
    results = check_tools()

    installed_tools = [
        tool for tool in results
        if tool["status"] == "Installed"
    ]

    if not installed_tools:
        print("\nNo installed tools available for updating.")
        logger.warning("No installed tools available for updating.")
        return

    print("\n========== UPDATE TOOLS ==========\n")

    for index, tool in enumerate(installed_tools, start=1):
        print(f"{index}. {tool['name']}")

    print("0. Cancel")

    choice = input("\nSelect a tool to update: ").strip()

    if choice == "0":
        print("Update cancelled.")
        logger.info("Tool update cancelled.")
        return

    if not choice.isdigit():
        print("Invalid selection.")
        logger.warning("Invalid tool update selection.")
        return

    selection = int(choice)

    if selection < 1 or selection > len(installed_tools):
        print("Invalid selection.")
        logger.warning("Out-of-range tool update selection.")
        return

    selected_tool = installed_tools[selection - 1]

    logger.info("Update requested for %s.", selected_tool["name"])

    update_tool(selected_tool["name"])


def display_dependencies():
    logger.info("Checking Python dependencies.")

    results = check_python_dependencies()

    print("\n========== PYTHON DEPENDENCIES ==========\n")

    for dependency in results:
        print(f"Dependency: {dependency['name']}")
        print(f"Module:     {dependency['module']}")
        print(f"Status:     {dependency['status']}")
        print(f"Version:    {dependency['version']}")
        print("-" * 40)

        logger.info(
            "Dependency %s status: %s, version: %s",
            dependency["name"],
            dependency["status"],
            dependency["version"]
        )


def install_missing_dependencies():
    results = check_python_dependencies()

    missing_dependencies = [
        dependency for dependency in results
        if dependency["status"] == "Missing"
    ]

    if not missing_dependencies:
        print("\nAll Python dependencies are already installed!")
        logger.info("No missing Python dependencies.")
        return

    print("\n========== MISSING DEPENDENCIES ==========\n")

    for index, dependency in enumerate(missing_dependencies, start=1):
        print(f"{index}. {dependency['name']}")

    print("0. Cancel")

    choice = input("\nSelect a dependency to install: ").strip()

    if choice == "0":
        print("Installation cancelled.")
        logger.info("Python dependency installation cancelled.")
        return

    if not choice.isdigit():
        print("Invalid selection.")
        logger.warning("Invalid Python dependency installation selection.")
        return

    selection = int(choice)

    if selection < 1 or selection > len(missing_dependencies):
        print("Invalid selection.")
        logger.warning("Out-of-range Python dependency installation selection.")
        return

    selected_dependency = missing_dependencies[selection - 1]

    logger.info(
        "Installation requested for Python dependency %s.",
        selected_dependency["name"]
    )

    install_python_dependency(selected_dependency["name"])


def main():
    logger.info("Application started.")

    while True:
        print("\n======================================")
        print("       eSim AUTOMATED TOOL MANAGER")
        print("======================================")
        print("1. Check Installed Tools")
        print("2. Check Tool Versions")
        print("3. Install Missing Tools")
        print("4. Update Installed Tools")
        print("5. Check Python Dependencies")
        print("6. Install Missing Python Dependencies")
        print("7. Exit")
        print("======================================")

        choice = input("Enter your choice: ").strip()

        logger.info("Menu selection: %s", choice)

        if choice == "1":
            display_installed_tools()

        elif choice == "2":
            display_tool_versions()

        elif choice == "3":
            install_missing_tools()

        elif choice == "4":
            update_installed_tools()

        elif choice == "5":
            display_dependencies()

        elif choice == "6":
            install_missing_dependencies()

        elif choice == "7":
            print("\nExiting eSim Automated Tool Manager.")
            logger.info("Application exited.")
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 7.")
            logger.warning("Invalid menu choice: %s", choice)


if __name__ == "__main__":
    main()