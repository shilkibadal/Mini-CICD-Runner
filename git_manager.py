import subprocess


def check_git_status():

    try:
        result = subprocess.run(
            "git status --short",
            shell=True,
            capture_output=True,
            text=True
        )

        if result.stdout.strip():

            return {
                "status": "CHANGES_FOUND",
                "details": result.stdout
            }

        else:

            return {
                "status": "CLEAN",
                "details": "No changes detected"
            }


    except Exception as e:

        return {
            "status": "ERROR",
            "details": str(e)
        }