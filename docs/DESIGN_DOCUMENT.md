# eSim Automated Tool Manager – Design Document

## 1. Project Overview

The eSim Automated Tool Manager is a Python-based command-line application designed to simplify the management of software tools and Python dependencies required for the eSim environment.

The application helps users identify installed tools, check their versions, install missing tools, update existing tools, and manage Python dependencies.

## 2. Project Objectives

- Automate the detection of required software tools.
- Display installed tool versions.
- Install missing system tools.
- Update installed system tools.
- Check required Python dependencies.
- Install missing Python packages.
- Maintain application logs for monitoring and debugging.

## 3. Technologies Used

- Programming Language: Python
- Operating System: Ubuntu Linux (WSL2)
- Configuration: JSON
- Package Management: APT and pip
- Testing Framework: Pytest
- Version Control: Git and GitHub
- Logging: Python logging module

## 4. System Architecture

The application follows a modular architecture. Each module is responsible for a specific task.

The following diagram illustrates the architecture
of the eSim Automated Tool Manager.

```mermaid
flowchart TD
    A[User] --> B[main.py - Main Application]

    B --> C[Tool Checker]
    B --> D[Version Checker]
    B --> E[Installer]
    B --> F[Updater]
    B --> G[Dependency Checker]
    B --> H[Dependency Installer]

    C --> I[tools.json]
    D --> I
    E --> I
    F --> I
    G --> I
    H --> I

    B --> J[Logger]
    C --> J
    D --> J
    E --> J
    F --> J
```

### Main Application

`main.py` provides the command-line menu and connects all modules.

### Tool Checker

`modules/tool_checker.py`

Detects whether configured system tools are installed using executable-path detection.

### Version Checker

`modules/version_checker.py`

Executes version commands and retrieves installed software versions.

### Installer

`modules/installer.py`

Installs supported missing system tools using the APT package manager after user confirmation.

### Updater

`modules/updater.py`

Checks and updates supported installed system tools using APT.

### Dependency Checker

`modules/dependency_checker.py`

Checks whether configured Python dependencies are available and retrieves their versions.

### Dependency Installer

`modules/dependency_installer.py`

Installs supported missing Python packages using pip.

### Logger

`modules/logger.py`

Records application activities, errors, and important events in a rotating log file.

## 5. Configuration Management

The application uses:

`config/tools.json`

This file stores system tool information, including names, executable commands, version commands, and package names.

It also contains the Python dependencies that the application checks.

## 6. Application Workflow

1. The user starts the application using `python main.py`.
2. The application displays the main menu.
3. The user selects an operation.
4. The corresponding module performs the requested task.
5. The result is displayed in the terminal.
6. Important events are recorded in the application log.

## 7. Supported Tools

- Python
- Git
- Ngspice
- KiCad

## 8. Python Dependencies

The configured Python dependencies include:

- NumPy
- Requests
- Pytest

## 9. Testing and Validation

The project uses Pytest for automated testing.

The test cases cover:

- Installed and missing tool detection.
- Tool version checking.
- Installed and missing Python dependency detection.
- Successful and cancelled installation operations.
- Invalid package handling.
- Unsupported operating systems.
- Tool installation and update failures.

The latest recorded test run completed with 17 passing tests.

## 10. Logging and Error Handling

The application uses Python's logging module with a rotating file handler.

Log entries contain timestamps, severity levels, and messages. This helps track application operations and troubleshoot errors.

Log files are stored in the `logs/` directory and are excluded from Git using `.gitignore`.

## 11. Limitations

- System tool installation and updating currently support Linux distributions using APT.
- Administrative permissions may be required for system package operations.
- The configured tool list and supported packages are maintained in the JSON configuration file.

## 12. Future Improvements

- Add support for additional Linux package managers.
- Introduce a graphical user interface.
- Add automatic dependency resolution.
- Improve compatibility checks across different Linux distributions.
- Add more automated integration tests.

## 13. Conclusion

The eSim Automated Tool Manager provides a modular approach to managing system tools and Python dependencies. It combines software detection, version checking, installation, updating, logging, and automated testing in a single command-line application.