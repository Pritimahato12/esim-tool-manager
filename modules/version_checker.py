import subprocess
import shlex

from modules.tool_checker import load_tools


def get_tool_versions():
    """Retrieve versions of installed configured tools."""

    tools = load_tools()
    results = []

    for tool in tools:
        try:
            command = shlex.split(tool["version_command"])

            completed_process = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=10
            )

            output = (
                completed_process.stdout.strip()
                or completed_process.stderr.strip()
            )

            if completed_process.returncode == 0 and output:
                version = output.splitlines()[0]

                if tool["name"] == "Ngspice":
                    for line in output.splitlines():
                        if "ngspice-" in line:
                            version = line.strip().replace("**", "").strip()
                            break
            else:
                version = "Version unavailable"

        except FileNotFoundError:
            version = "Not installed"

        except subprocess.TimeoutExpired:
            version = "Timed out"

        except Exception as error:
            version = f"Error: {error}"

        results.append({
            "name": tool["name"],
            "version": version
        })

    return results