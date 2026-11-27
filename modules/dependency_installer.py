# import subprocess
# import sys

# from modules.dependency_checker import load_python_dependencies


# ALLOWED_PACKAGES = {"numpy", "requests", "pytest"}


# def install_python_dependency(dependency_name):
#     """Install a configured Python dependency."""

#     dependencies = load_python_dependencies()

#     selected_dependency = next(
#         (
#             dependency for dependency in dependencies
#             if dependency["name"].lower() == dependency_name.lower()
#             or dependency["module"].lower() == dependency_name.lower()
#         ),
#         None
#     )

#     if selected_dependency is None:
#         print(f"Dependency '{dependency_name}' is not configured.")
#         return False

#     package = selected_dependency["module"].lower()

#     if package not in ALLOWED_PACKAGES:
#         print("Package is not allowed for installation.")
#         return False

#     print(f"\nSelected dependency: {selected_dependency['name']}")
#     print(f"Package: {package}")

#     confirmation = input(
#         f"Do you want to install {package}? (y/n): "
#     ).strip().lower()

#     if confirmation != "y":
#         print("Installation cancelled.")
#         return False

#     try:
#         print(f"\nInstalling {package}...")

#         subprocess.run(
#             [sys.executable, "-m", "pip", "install", package],
#             check=True
#         )

#         print(f"\n{package} installed successfully!")
#         return True

#     except subprocess.CalledProcessError as error:
#         print(f"\nInstallation failed. Exit code: {error.returncode}")
#         return False

#     except Exception as error:
#         print(f"\nUnexpected error: {error}")
#         return False

import subprocess
import sys

from modules.dependency_checker import load_python_dependencies
from modules.logger import get_logger


logger = get_logger()

ALLOWED_PACKAGES = {"numpy", "requests", "pytest"}


def install_python_dependency(dependency_name):
    """Install a configured Python dependency."""

    logger.info("Dependency installation requested for %s.", dependency_name)

    dependencies = load_python_dependencies()

    selected_dependency = next(
        (
            dependency for dependency in dependencies
            if dependency["name"].lower() == dependency_name.lower()
            or dependency["module"].lower() == dependency_name.lower()
        ),
        None
    )

    if selected_dependency is None:
        print(f"Dependency '{dependency_name}' is not configured.")
        logger.error("Dependency %s is not configured.", dependency_name)
        return False

    package = selected_dependency["module"].lower()

    if package not in ALLOWED_PACKAGES:
        print("Package is not allowed for installation.")
        logger.warning("Blocked installation for package %s.", package)
        return False

    print(f"\nSelected dependency: {selected_dependency['name']}")
    print(f"Package: {package}")

    confirmation = input(
        f"Do you want to install {package}? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Installation cancelled.")
        logger.info("Installation cancelled for %s.", package)
        return False

    try:
        logger.info("Installing Python package %s.", package)

        subprocess.run(
            [sys.executable, "-m", "pip", "install", package],
            check=True
        )

        print(f"\n{package} installed successfully!")
        logger.info("Package %s installed successfully.", package)
        return True

    except subprocess.CalledProcessError as error:
        print(f"\nInstallation failed. Exit code: {error.returncode}")
        logger.error("Installation failed for %s: %s", package, error)
        return False

    except Exception as error:
        print(f"\nUnexpected error: {error}")
        logger.exception("Unexpected installation error for %s.", package)
        return False