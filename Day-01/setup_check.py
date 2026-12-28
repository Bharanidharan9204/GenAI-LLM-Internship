"""Check whether Python, a virtual environment, and Git are available."""

import shutil
import subprocess
import sys


def main():
    print("Python setup")
    print("------------------------------")
    print("Python version:", sys.version.split()[0])
    print("Python executable:", sys.executable)

    if sys.prefix != sys.base_prefix:
        print("Virtual environment: ACTIVE")
    else:
        print("Virtual environment: NOT ACTIVE")
        print("Tip: activate your .venv environment and run this script again.")

    print("\nGit setup")
    print("------------------------------")

    git_path = shutil.which("git")

    if git_path is None:
        print("Git: NOT FOUND")
        print("Tip: install Git and reopen your terminal.")
    else:
        try:
            result = subprocess.run(
                ["git", "--version"],
                check=True,
                capture_output=True,
                text=True,
            )
            print("Git:", result.stdout.strip())
        except (subprocess.CalledProcessError, OSError) as error:
            print("Could not run Git:", error)

    print("\nSetup check complete.")


if __name__ == "__main__":
    main()
