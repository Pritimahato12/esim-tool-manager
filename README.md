# eSim Automated Tool Manager

## About the Project

This is a Python project that helps users manage development tools on a Linux system.

It can check which tools are installed, show their versions, install missing tools, and update existing tools. It can also check and install Python libraries.

I built this project to make tool installation and management easier.

## Features

- Check which tools are installed.
- Check the version of installed tools.
- Install missing tools.
- Update installed tools.
- Check required Python libraries.
- Install missing Python libraries.
- Save application activities in log files.
- Run automated tests using pytest.

## Tools Used

- Python
- Ubuntu (WSL2)
- APT
- pip
- JSON
- Pytest
- Git and GitHub

## Tools Supported

- Python
- Git
- Ngspice
- KiCad

## Project Structure

```text
esim-tool-manager/
│
├── config/
│   └── tools.json
│
├── logs/
├── modules/
│   ├── tool_checker.py
│   ├── version_checker.py
│   ├── installer.py
│   ├── updater.py
│   ├── dependency_checker.py
│   ├── dependency_installer.py
│   └── logger.py
│
├── tests/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone <https://github.com/Pritimahato12>
cd esim-tool-manager
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the environment

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

## Application Menu

The application has these options:

1. Check Installed Tools
2. Check Tool Versions
3. Install Missing Tools
4. Update Installed Tools
5. Check Python Dependencies
6. Install Missing Python Dependencies
7. Exit

## Run Tests

To run all the tests, use:

```bash
python -m pytest -v
```

Currently, all 17 automated tests are passing.

## Logging

The application saves logs in:

`logs/tool_manager.log`

These logs help track application activities and errors.

## Platform

This project was developed and tested on Ubuntu using WSL2.

Tool installation and updating currently work on Linux systems using APT.

## Future Improvements

- Add support for more tools.
- Support other Linux package managers.
- Improve error handling.
- Add more automated tests.
- Develop a graphical user interface.

## Author

Developed as a Python project to practise automation, dependency management, and software testing.