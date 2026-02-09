"""
Run a .sh file with bash and print its contents.

Usage:
  python 4_run_bash.py [path_to_sh]
"""

from pathlib import Path
import shutil
import subprocess
import sys


def find_bash() -> str | None:
    # First try PATH
    bash = shutil.which("bash")
    if bash:
        return bash

    # Then try a common Git Bash path
    git_bash = Path(r"C:\Program Files\Git\bin\bash.exe")
    return str(git_bash) if git_bash.exists() else None


def run_script(script_path: Path) -> int:
    if not script_path.exists():
        raise FileNotFoundError(
            f"File not found: {script_path}. "
            "Tip: pass the full path or run from the file's folder."
        )
    if script_path.suffix.lower() != ".sh":
        raise ValueError(f"Expected a .sh file, got: {script_path.name}")

    print("File contents:")
    print(script_path.read_text(encoding="utf-8"))

    bash = find_bash()
    if not bash:
        raise FileNotFoundError(
            "bash not found. Install Git Bash or add bash to PATH."
        )

    completed = subprocess.run([bash, str(script_path)], check=False)
    return completed.returncode


if __name__ == "__main__":
    if len(sys.argv) > 1:
        script = Path(sys.argv[1])
    else:
        script = Path(__file__).resolve().parent / "bash_example.sh"
    code = run_script(script)
    print("Exit code:", code)
    sys.exit(code)
