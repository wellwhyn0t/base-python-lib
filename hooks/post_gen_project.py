import shutil
import subprocess


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=False)


if __name__ == "__main__":
    if shutil.which("git"):
        run(["git", "init", "-b", "main"])

    if shutil.which("uv"):
        run(["uv", "sync"])
        run(["uv", "run", "pre-commit", "install"])
        run(["uv", "run", "pre-commit", "run", "--all-files"])

    if shutil.which("git"):
        run(["git", "add", "."])
        run(["git", "commit", "-m", "chore: initial commit"])
