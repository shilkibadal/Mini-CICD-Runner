import subprocess


def execute_command(command):

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )

        return {
            "status": "SUCCESS" if result.returncode == 0 else "FAILED",
            "output": result.stdout + result.stderr
        }

    except Exception as e:

        return {
            "status": "FAILED",
            "output": str(e)
        }