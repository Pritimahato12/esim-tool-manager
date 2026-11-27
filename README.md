# eSim Automated Tool Manager

## 1. About the Project

The eSim Automated Tool Manager is a Python-based command-line application designed to simplify the management of software tools and Python dependencies required for the eSim environment.

It helps users identify installed tools, check their versions, install missing tools, update existing tools, and manage Python dependencies.

The project uses a modular architecture with JSON-based configuration, logging, error handling, and automated testing.

## 2. Features

- Detect installed and missing system tools.
- Check installed software versions.
- Install missing system tools.
- Update installed system tools.
- Check required Python dependencies.
- Install missing Python packages.
- Maintain application logs.
- Use JSON configuration for managing tools and dependencies.
- Handle installation errors and user cancellations.
- Run automated tests using Pytest.

## 3. Technologies Used

- Programming Language: Python
- Operating System: Ubuntu Linux (WSL2)
- Package Manager: APT and pip
- Configuration: JSON
- Testing Framework: Pytest
- Version Control: Git and GitHub
- Logging: Python logging module

## 4. Supported Tools

The application is configured to manage the following system tools:

- Python
- Git
- Ngspice
- KiCad

The Python dependencies configured in the application include:

- NumPy
- Requests
- Pytest

## 5. Project Structure

```text
esim-tool-manager/
│
├── config/
│   └── tools.json
│
├── docs/
│   └── DESIGN_DOCUMENT.md
│
├── modules/
│   ├── __init__.py
│   ├── tool_checker.py
│   ├── version_checker.py
│   ├── installer.py
│   ├── updater.py
│   ├── dependency_checker.py
│   ├── dependency_installer.py
│   └── logger.py
│
├── tests/
│   ├── test_checker.py
│   ├── test_version_checker.py
│   ├── test_dependency_checker.py
│   ├── test_dependency_installer.py
│   ├── test_installer.py
│   └── test_updater.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

The `logs/` directory is generated automatically when the application runs.

## 6. Prerequisites

Before running the project, make sure you have:

- Ubuntu Linux or Ubuntu through WSL2.
- Python 3.
- pip.
- Git.
- Internet connectivity for package installation.

Install the basic prerequisites using:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
```

## 7. How to Install and Run

### Step 1: Clone the Repository

```bash
git clone https://github.com/Pritimahato12/esim-tool-manager.git
```

### Step 2: Navigate to the Project Directory

```bash
cd esim-tool-manager
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv venv
```

### Step 4: Activate the Virtual Environment

```bash
source venv/bin/activate
```

### Step 5: Install Python Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python main.py
```

## 8. Application Menu

The application provides the following options:

1. Check Installed Tools
2. Check Tool Versions
3. Install Missing Tools
4. Update Installed Tools
5. Check Python Dependencies
6. Install Missing Python Dependencies
7. Exit

Select an option from the menu to perform the corresponding operation.

System tool installation and updating may require administrator privileges through sudo.

## 9. Running Automated Tests

The project uses Pytest for automated testing.

Run all tests using:

```bash
python -m pytest -v
```

The latest recorded test execution completed successfully with 17 passing tests.

## 10. Logging

The application uses Python's logging module with a rotating file handler.

Log files are stored in:

```text
logs/tool_manager.log
```

The logs help track application activities, errors, and important events.

The logs directory is generated automatically and excluded from Git.

## 11. Configuration Management

The application uses:

```text
config/tools.json
```

This configuration file stores system tool information, including executable commands, version commands, and package names.

It also contains the Python dependencies managed by the application.

## 12. Platform Support and Limitations

- Developed and tested on Ubuntu using WSL2.
- System tool installation and updating currently support Linux distributions using APT.
- Administrator permissions may be required for system package operations.
- The configured tool list can be modified through the JSON configuration file.

## 13. Future Improvements

- Add support for additional Linux package managers.
- Support more development tools.
- Improve compatibility across Linux distributions.
- Add additional automated tests.
- Develop a graphical user interface.

## 14. Author

Developed as a Python project to practise automation, dependency management, modular programming, and software testing.